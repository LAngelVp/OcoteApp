import ast
from datetime import UTC, date, datetime
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock
from uuid import uuid4
from zoneinfo import ZoneInfo

import pytest
from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.dialects import postgresql

from app.core.errors import CommandError
from app.models.identity import Department, Priority
from app.models.operations import AnnualPlan, Objective, Subtask, Task, TaskHistory
from app.schemas.operations import Cancellation, ObjectiveUpdate, SubtaskCancellation, SubtaskCreate
from app.services import operations


def test_active_scope_excludes_cancelled_ancestors_and_preserves_rbac():
    for model in (AnnualPlan, Objective, Task):
        query = operations.scope(select(model.id), model, SimpleNamespace(role="admin"))
        sql = str(query.compile(dialect=postgresql.dialect()))
        assert f"{model.__tablename__}.cancelled_at IS NULL" in sql
        if model is Task:
            assert "objectives.cancelled_at IS NULL" in sql
            assert "annual_plans.cancelled_at IS NULL" in sql
    user = SimpleNamespace(role="colaborador", id=uuid4())
    sql = str(operations.scope(select(Task.id), Task, user).compile())
    assert "tasks.assignee_id =" in sql


def test_progress_excludes_cancelled_subtasks_and_keeps_exact_rn03():
    db = MagicMock()
    identity = uuid4()
    db.execute.return_value.all.return_value = [(identity, 50)]
    assert operations.progress_batch(db, SimpleNamespace(role="admin"), [identity]) == {
        identity: 50.0,
    }
    sql = str(db.execute.call_args.args[0].compile(dialect=postgresql.dialect()))
    assert "subtasks.cancelled_at IS NULL" in sql
    assert operations.task_progress(1, 3, False) == Fraction(100, 3)
    assert operations.task_progress(1, 2, False) == 50


def context(monkeypatch, model, role="admin"):
    user = SimpleNamespace(id=uuid4(), role=role, department_id=uuid4())
    common = {"id": uuid4(), "version": 7, "created_at": datetime(2026, 1, 1, tzinfo=UTC),
              "updated_at": datetime(2026, 1, 1, tzinfo=UTC), "created_by": user.id,
              "title": "Synthetic", "start_date": date(2026, 1, 1),
              "due_date": date(2027, 1, 1), "cancelled_at": None}
    plan = AnnualPlan(**common, status="active", horizon_type="annual")
    objective = Objective(**{**common, "id": uuid4()}, annual_plan_id=plan.id,
                          department_id=user.department_id, horizon_type="annual")
    priority = Priority(id=uuid4(), code="normal", name="Normal", version=1)
    task = Task(**{**common, "id": uuid4()}, objective_id=objective.id,
                assignee_id=user.id, priority_id=priority.id, original_due_date=common["due_date"])
    child = Subtask(**{**common, "id": uuid4()}, task_id=task.id, status="pending",
                    original_due_date=common["due_date"])
    records = {
        AnnualPlan: plan, Objective: objective, Task: task, Subtask: child, Priority: priority,
    }
    db = MagicMock()
    db.get.side_effect = lambda selected, _identity: records[selected]
    db.scalar.return_value = None
    db.execute.return_value.one.return_value = (2, 1)
    monkeypatch.setattr(operations, "instant", lambda _db: datetime(2026, 12, 21, tzinfo=UTC))
    monkeypatch.setattr(operations, "timezone", lambda _db: ZoneInfo("UTC"))
    monkeypatch.setattr(operations, "lock_context", lambda _db, _user, **keys: (
        keys.get("plan") or plan, keys.get("objective"), keys.get("task"), keys.get("subtask")))
    from app.services import collaboration

    monkeypatch.setattr(collaboration, "task_indicators", lambda *_args: {})
    request = SimpleNamespace(state=SimpleNamespace(request_id=str(uuid4())))
    return db, user, records[model], task, objective, plan, request


@pytest.mark.parametrize("model", [AnnualPlan, Objective, Task, Subtask])
def test_cancellation_is_audited_append_only_and_versioned(monkeypatch, model):
    db, user, record, task, _, _, request = context(monkeypatch, model)
    body = (SubtaskCancellation(expected_version=7, expected_task_version=7,
                                reason="Synthetic justified cancellation") if model is Subtask
            else Cancellation(expected_version=7, reason="Synthetic justified cancellation"))
    audited = MagicMock()
    monkeypatch.setattr(operations, "audit", audited)
    original_due = getattr(record, "original_due_date", None)
    result = operations.cancel_record(db, user, model, record.id, body, request)
    assert record.version == 8 and record.cancelled_by == user.id
    assert record.cancel_reason == body.reason
    assert getattr(record, "original_due_date", None) == original_due
    assert audited.call_args.kwargs["after"]["reason"] == body.reason
    db.delete.assert_not_called()
    if model in (Task, Subtask):
        events = [call.args[0] for call in db.add.call_args_list
                  if isinstance(call.args[0], TaskHistory)]
        assert len(events) == 1
        assert events[0].event_type == ("task_cancelled" if model is Task else "subtask_cancelled")
        assert events[0].reason == body.reason
    if model is Subtask:
        assert task.version == 8 and result["task"]["progress_percent"] == 50
        assert result["task"]["pending_closure"] is False


@pytest.mark.parametrize("model,role", [(AnnualPlan, "colaborador"), (Objective, "colaborador"),
                                     (Task, "colaborador"), (Task, "gerente")])
def test_forbidden_cancellation_roles_fail_before_lookup(model, role):
    db = MagicMock()
    with pytest.raises(CommandError) as error:
        operations.cancel_record(db, SimpleNamespace(role=role), model, uuid4(),
                                 Cancellation(expected_version=1, reason="Synthetic reason"), None)
    assert error.value.status == 403
    db.get.assert_not_called()


@pytest.mark.parametrize("third_party", [False, True])
def test_collaborator_cancels_only_pending_subtask_on_owned_open_task(monkeypatch, third_party):
    db, user, child, task, _, _, request = context(monkeypatch, Subtask, "colaborador")
    if third_party:
        task.assignee_id = uuid4()
    body = SubtaskCancellation(
        expected_version=7, expected_task_version=7, reason="Synthetic reason")
    if third_party:
        with pytest.raises(CommandError) as error:
            operations.cancel_record(db, user, Subtask, child.id, body, request)
        assert error.value.status == 403
    else:
        operations.cancel_record(db, user, Subtask, child.id, body, request)
        assert child.cancelled_by == user.id and task.version == 8


@pytest.mark.parametrize("block", ["version", "task_version", "completed", "parent_closed",
                                 "final_evaluation", "already_cancelled"])
def test_subtask_cancellation_guards_are_409_and_do_not_write(monkeypatch, block):
    db, user, child, task, _, plan, request = context(monkeypatch, Subtask)
    body = SubtaskCancellation(expected_version=6 if block == "version" else 7,
        expected_task_version=6 if block == "task_version" else 7, reason="Synthetic reason")
    if block == "completed":
        child.completed_at = datetime.now(UTC)
    if block == "parent_closed":
        plan.status = "closed"
    if block == "final_evaluation":
        db.scalar.return_value = uuid4()
    if block == "already_cancelled":
        child.cancelled_at = datetime.now(UTC)
    with pytest.raises(CommandError) as error:
        operations.cancel_record(db, user, Subtask, child.id, body, request)
    assert error.value.status == 409
    assert task.version == 7 and child.version == 7
    db.add.assert_not_called()


@pytest.mark.parametrize("model", [AnnualPlan, Objective])
@pytest.mark.parametrize("evaluation", [False, True])
def test_planning_cancellation_blocks_active_children_or_any_evaluation(monkeypatch, model,
                                                                     evaluation):
    db, user, record, _, _, _, request = context(monkeypatch, model)
    db.scalar.side_effect = [None, uuid4()] if evaluation else [uuid4()]
    with pytest.raises(CommandError) as error:
        body = Cancellation(expected_version=7, reason="Synthetic reason")
        operations.cancel_record(db, user, model, record.id, body, request)
    assert error.value.status == 409
    assert record.version == 7 and record.cancelled_at is None


@pytest.mark.parametrize("reason", ["", "short", " " * 12, "x" * 2001])
def test_cancellation_requires_real_reason(reason):
    with pytest.raises(ValidationError):
        Cancellation(expected_version=1, reason=reason)


def test_collaborator_creates_subtask_only_for_own_task(monkeypatch):
    db, user, _, task, objective, plan, request = context(monkeypatch, Task, "colaborador")
    monkeypatch.setattr(operations, "task_context", lambda *_args, **_keys:
                        (plan, objective, task, None))
    monkeypatch.setattr(operations, "task_view", lambda *_args: {"version": task.version})
    body = SubtaskCreate(expected_version=7, title="Synthetic child",
                        start_date="2026-12-21", due_date="2027-01-01")
    result = operations.change_subtask(db, user, task.id, body, request, "subtask_created")
    assert result["task"]["version"] == 8
    task.assignee_id = uuid4()
    with pytest.raises(CommandError) as error:
        operations.change_subtask(db, user, task.id, body, request, "subtask_created")
    assert error.value.status == 403


def test_migration_0013_structure_and_previous_revisions_untouched():
    file = Path(__file__).parents[1] / "alembic/versions/20261221_0013_core_cancellation.py"
    source = file.read_text(encoding="utf-8")
    tree = ast.parse(source)
    values = {node.targets[0].id: ast.literal_eval(node.value) for node in tree.body
              if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)}
    assert values["revision"] == "20261221_0013"
    assert values["down_revision"] == "20261130_0012"
    assert "GRANT" not in source and "DELETE' OR TG_TABLE_NAME='task_history'" in source
    assert "task_cancelled" in source and "subtask_cancelled" in source
    assert "NEW.original_due_date<>OLD.original_due_date" in source
    assert "OLD.completed_at IS NOT NULL" in source
    assert "FROM tasks WHERE objective_id=OLD.id" in source


@pytest.mark.parametrize("has_tasks", [False, True])
def test_objective_department_changes_only_without_any_tasks(monkeypatch, has_tasks):
    db, user, record, _, _, _, request = context(monkeypatch, Objective)
    previous = record.department_id
    department = Department(id=uuid4(), is_active=True)
    lookup = db.get.side_effect
    db.get.side_effect = lambda model, identity: department if model is Department else lookup(
        model, identity)
    db.scalar.return_value = uuid4() if has_tasks else None
    body = ObjectiveUpdate(expected_version=7, title="Changed", description="Updated",
                           department_id=department.id)
    if has_tasks:
        with pytest.raises(CommandError) as error:
            operations.update_planning(db, user, record, body, request, "objective_updated")
        assert error.value.status == 409 and record.department_id == previous
    else:
        result = operations.update_planning(db, user, record, body, request, "objective_updated")
        assert record.department_id == department.id and result["version"] == 8


def test_objective_title_edit_does_not_null_an_omitted_department(monkeypatch):
    db, user, record, _, _, _, request = context(monkeypatch, Objective)
    previous = record.department_id
    operations.update_planning(db, user, record,
        ObjectiveUpdate(expected_version=7, title="Changed", description="Updated"),
        request, "objective_updated")
    assert record.department_id == previous


@pytest.mark.parametrize("block", ["completed", "parent_closed", "final_evaluation", "version"])
def test_task_cancellation_protects_closed_and_final_work(monkeypatch, block):
    db, user, record, _, _, plan, request = context(monkeypatch, Task)
    if block == "completed":
        record.completed_at = datetime.now(UTC)
    if block == "parent_closed":
        plan.status = "closed"
    if block == "final_evaluation":
        db.scalar.return_value = uuid4()
    with pytest.raises(CommandError) as error:
        operations.cancel_record(db, user, Task, record.id,
            Cancellation(expected_version=6 if block == "version" else 7,
                         reason="Synthetic justified reason"), request)
    assert error.value.status == 409 and record.version == 7


def test_task_cancellation_removes_only_its_draft_items_atomically(monkeypatch):
    from app.services import evaluations

    db, user, record, _, _, _, request = context(monkeypatch, Task)
    prune = MagicMock()
    monkeypatch.setattr(evaluations, "remove_cancelled_task", prune)
    operations.cancel_record(db, user, Task, record.id,
        Cancellation(expected_version=7, reason="Synthetic justified reason"), request)
    prune.assert_called_once_with(db, record, user, request)
    assert record.cancelled_at is not None


def test_draft_pruning_keeps_other_snapshots_evaluator_and_period(monkeypatch):
    from app.models.evaluations import Evaluation, EvaluationItem
    from app.services import evaluations

    db = MagicMock()
    identity = uuid4()
    record = Evaluation(
        id=uuid4(), version=4, metrics={"task_count": 2, "evaluator": {"id": "old"}},
        period_start=date(2026, 1, 1), period_end=date(2026, 11, 1), status="draft",
    )
    retained = {"id": str(uuid4()), "title": "Frozen other snapshot"}
    db.scalars.side_effect = [[record], [EvaluationItem(snapshot_data=retained)]]
    monkeypatch.setattr(evaluations.analytics, "summarize", lambda rows: {"task_count": len(rows)})
    replaced = MagicMock()
    monkeypatch.setattr(evaluations, "replace_items", replaced)
    monkeypatch.setattr(operations, "instant", lambda _db: datetime(2026, 12, 21, tzinfo=UTC))
    audited = MagicMock()
    monkeypatch.setattr(operations, "administrative_event", audited)
    evaluations.remove_cancelled_task(db,
        SimpleNamespace(id=identity, cancel_reason="Synthetic reason"), SimpleNamespace(), None)
    replaced.assert_called_once_with(db, record, [retained])
    assert record.metrics == {"task_count": 1, "evaluator": {"id": "old"}}
    assert record.version == 5 and record.period_end == date(2026, 11, 1)
    sql = str(db.scalars.call_args_list[0].args[0].compile())
    assert "evaluations.status =" in sql and "FOR UPDATE" in sql
    audited.assert_called_once()