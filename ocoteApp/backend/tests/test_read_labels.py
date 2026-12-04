from copy import deepcopy
from types import SimpleNamespace
from unittest.mock import MagicMock
from uuid import uuid4

import pytest
from sqlalchemy import select

from app.models.identity import User
from app.services import read_labels


def test_names_are_additive_and_only_requested_identities_are_queried():
    identity = uuid4()
    row = {"owner_id": identity, "purpose": "backup", "version": 2}
    db = MagicMock()
    db.scalars.return_value = [SimpleNamespace(id=identity, display_name="Ana Lopez")]
    result = read_labels.vault_labels(db, [row])
    assert result == [{**row, "owner_name": "Ana Lopez"}]
    assert "owner_name" not in row
    query = db.scalars.call_args.args[0]
    assert identity in next(iter(query.compile().params.values()))


def test_user_labels_preserve_reader_scope_and_absent_names():
    identity, department = uuid4(), uuid4()
    db = MagicMock()
    db.scalars.return_value = []
    row = {"actor_id": identity, "event_type": "task_created"}
    query = select(User).where(User.department_id == department, User.is_active)
    assert read_labels.user_labels(db, [row], "actor_id", query) == [{**row, "actor_name": None}]
    compiled = db.scalars.call_args.args[0].compile()
    assert "department_id" in str(compiled) and "is_active" in str(compiled)
    assert department in compiled.params.values()


def test_dependency_titles_use_the_same_task_scope_and_do_not_mutate_ids():
    predecessor, successor, actor = uuid4(), uuid4(), uuid4()
    row = {"predecessor_task_id": predecessor, "successor_task_id": successor, "active": True}
    db = MagicMock()
    db.execute.return_value = [(predecessor, "Preparar informe")]
    result = read_labels.dependency_labels(db, SimpleNamespace(id=actor, role="colaborador"), [row])
    assert result == [
        {**row, "predecessor_task_title": "Preparar informe", "successor_task_title": None}
    ]
    compiled = db.execute.call_args.args[0].compile()
    assert "assignee_id" in str(compiled) and actor in compiled.params.values()


def test_empty_read_label_pages_never_query_or_create_data():
    db = MagicMock()
    assert read_labels.vault_labels(db, []) == []
    assert read_labels.dependency_labels(db, SimpleNamespace(role="admin"), []) == []
    assert read_labels.task_actors(db, None, [], "actor_id") == []
    db.assert_not_called()
    db.scalars.assert_not_called()
    db.execute.assert_not_called()
    db.add.assert_not_called()
    db.get.assert_not_called()


def test_related_service_names_are_bounded_to_references_without_overwriting_names():
    from app.models.platform import IntegrationConfig

    identity = uuid4()
    db = MagicMock()
    db.execute.return_value = [(identity, "Conector de equipo")]
    row = {"integration_id": identity, "enabled": False}
    result = read_labels.related_names(
        db, [row], "integration_id", IntegrationConfig, IntegrationConfig.name
    )
    assert result == [{**row, "integration_name": "Conector de equipo"}]
    query = db.execute.call_args.args[0]
    assert identity in next(iter(query.compile().params.values()))
    db.reset_mock()
    assert (
        read_labels.related_names(
            db, result, "integration_id", IntegrationConfig, IntegrationConfig.name
        )
        == result
    )
    db.execute.assert_not_called()


def test_vault_can_name_an_existing_instance_without_inventing_a_human_owner():
    identity = uuid4()
    db = MagicMock()
    db.scalars.return_value = []
    db.execute.side_effect = [[], [], [(identity, "Instalacion OCOTE")]]
    result = read_labels.vault_labels(db, [{"owner_id": identity, "purpose": "backup"}])
    assert result == [
        {"owner_id": identity, "purpose": "backup", "owner_name": "Instalacion OCOTE"}
    ]
    assert "deployment_instances" in str(db.execute.call_args.args[0])


def test_history_resolves_nested_references_without_changing_snapshots():
    from app.models.collaboration import Comment, CustomFieldOption
    from app.models.identity import Priority, WorkflowStage, WorkflowTransition
    from app.models.operations import EvidenceFile, Objective, Subtask, Task

    identities = {key: uuid4() for key in (
        "actor", "task", "objective", "department", "open", "closed", "priority",
        "evidence", "subtask", "option", "comment", "transition",
    )}
    task = Task(id=identities["task"], assignee_id=identities["actor"],
                objective_id=identities["objective"])
    db = MagicMock()
    db.get.return_value = Objective(department_id=identities["department"])
    labels = {
        User: [(identities["actor"], "Ana Lopez")],
        Task: [(task.id, "Preparar informe")],
        Objective: [(task.objective_id, "Planear el trimestre")],
        WorkflowStage: [(identities["open"], "Por iniciar"),
                        (identities["closed"], "Finalizada")],
        Priority: [(identities["priority"], "Urgente")],
        EvidenceFile: [(identities["evidence"], "informe.pdf")],
        Subtask: [(identities["subtask"], "Revisar cifras")],
        CustomFieldOption: [(identities["option"], "Revisado")],
        Comment: [(identities["comment"], "Comentarios del mismo recurso")],
        WorkflowTransition: [(identities["transition"], "Por iniciar a Finalizada")],
    }

    def execute(query):
        assert query.compile().params
        return labels.get(query.column_descriptions[0]["entity"], [])

    db.execute.side_effect = execute
    before = {"id": str(task.id), "stage_id": str(identities["open"]),
              "stage_name": "Nombre capturado al inicio",
              "priority_id": str(identities["priority"]), "created_by": str(identities["actor"])}
    after = {**before, "stage_id": str(identities["closed"]), "stage_name": None,
             "evidence_ids": [str(identities["evidence"])],
             "stage_rules": {"id": str(identities["closed"]), "kind": "completed"},
             "transition_id": str(identities["transition"]),
             "metadata": [{"option_ids": [str(identities["option"])],
                           "parent_comment_id": str(identities["comment"]) }]}
    rows = [{"actor_id": str(identities["actor"]), "subtask_id": str(identities["subtask"]),
             "event_type": "stage_changed", "before_data": before, "after_data": after}]
    original = deepcopy(rows)
    result = read_labels.history_labels(
        db, SimpleNamespace(role="colaborador", id=task.assignee_id), task, rows
    )
    assert rows == original
    event = result[0]
    assert event["actor_name"] == "Ana Lopez"
    assert event["subtask_name"] == "Revisar cifras"
    assert event["before_data"]["stage_name"] == "Nombre capturado al inicio"
    assert event["after_data"]["stage_name"] == "Finalizada"
    assert event["after_data"]["stage_rules"]["name"] == "Finalizada"
    assert event["after_data"]["evidence_names"] == ["informe.pdf"]
    assert event["after_data"]["metadata"][0]["option_names"] == ["Revisado"]
    assert event["after_data"]["metadata"][0]["parent_comment_name"].startswith("Comentarios")
    assert event["after_data"]["transition_name"] == "Por iniciar a Finalizada"
    assert event["before_data"]["created_by_name"] == "Ana Lopez"
    assert event["before_data"]["id"] == str(task.id)
    db.add.assert_not_called()
    db.commit.assert_not_called()
    db.flush.assert_not_called()


def test_history_missing_names_stay_absent_and_queries_keep_each_resource_scope():
    from app.models.operations import Objective, Task

    actor, department, task_id = uuid4(), uuid4(), uuid4()
    task = Task(id=task_id, assignee_id=actor, objective_id=uuid4())
    db = MagicMock()
    db.get.return_value = Objective(department_id=department)
    db.execute.return_value = []
    fields = ("actor_id", "assignee_id", "task_id", "objective_id", "subtask_id",
              "evidence_id", "parent_comment_id", "option_id", "tag_id", "actor_service_id")
    snapshot = {field: str(uuid4()) for field in fields}
    rows = [{"before_data": snapshot, "after_data": {"stage_id": "malformed"}}]
    result = read_labels.history_labels(db, SimpleNamespace(id=actor, role="colaborador"),
                                        task, rows)
    for field in fields:
        assert result[0]["before_data"][field.removesuffix("_id") + "_name"] is None
    queries = [call.args[0].compile() for call in db.execute.call_args_list]
    users = next(query for query in queries if "users.display_name" in str(query))
    assert "is_active" in str(users) and "department_id" in str(users)
    assert actor in users.params.values() and department in users.params.values()
    for table in ("tasks", "objectives", "subtasks", "evidence_files", "comments",
                  "service_principals"):
        query = next(query for query in queries if str(query).startswith("SELECT " + table + "."))
        assert "assignee_id" in str(query) or task_id in query.params.values()
    comments = next(query for query in queries if "comments.annulled_at" in str(query))
    assert "current_revision" in str(comments) and "annulment IS false" in str(comments)
    assert "_name" not in str(rows)
    db.add.assert_not_called()


def test_workflow_names_include_inactive_references_and_preserve_original_ids():
    from app.models.identity import WorkflowStage

    origin, destination = uuid4(), uuid4()
    row = {"from_stage_id": origin, "to_stage_id": destination, "allowed_roles": ["lider"]}
    db = MagicMock()
    db.execute.side_effect = [[(origin, "Revision")], [(destination, "Terminado")]]
    result = read_labels.workflow_labels(db, [row])
    assert result == [{**row, "from_stage_name": "Revision", "to_stage_name": "Terminado"}]
    assert "from_stage_name" not in row
    for call in db.execute.call_args_list:
        query = call.args[0]
        assert query.column_descriptions[0]["entity"] is WorkflowStage
        assert "is_active" not in str(query)


def test_history_get_preserves_cursor_contract_and_checks_access_before_names(monkeypatch):
    from app.core.errors import CommandError
    from app.models.operations import Objective, Task, TaskHistory
    from app.routers import operations

    actor, task_id = uuid4(), uuid4()
    task = Task(id=task_id, assignee_id=actor, objective_id=uuid4())
    snapshot = {"title": "Titulo original", "assignee_id": str(actor)}
    record = TaskHistory(id=uuid4(), task_id=task_id, actor_id=actor,
                         before_data=snapshot, after_data={"version": 2}, event_type="task_updated")
    db = MagicMock()
    db.get.return_value = Objective(department_id=uuid4())
    db.scalars.return_value = [record]
    db.execute.return_value = [(actor, "Ana Lopez")]
    visible = MagicMock(return_value=task)
    monkeypatch.setattr(operations.service, "visible", visible)
    user = SimpleNamespace(role="admin", id=actor)
    response = operations.history(task_id, user, db, limit=5)
    assert set(response) == {"items", "next_cursor"}
    assert response["next_cursor"] is None
    assert response["items"][0]["actor_name"] == "Ana Lopez"
    assert response["items"][0]["before_data"]["assignee_name"] == "Ana Lopez"
    assert record.before_data == snapshot and "assignee_name" not in snapshot
    visible.assert_called_once_with(db, Task, task_id, user)
    db.reset_mock()
    visible.side_effect = CommandError(404, "RESOURCE_NOT_FOUND")
    with pytest.raises(CommandError):
        operations.history(task_id, user, db, limit=5)
    db.execute.assert_not_called()
    db.scalars.assert_not_called()


def test_transition_get_list_and_detail_use_additive_names(monkeypatch):
    from app.routers import administration

    origin, destination, identity = uuid4(), uuid4(), uuid4()
    row = {"id": identity, "from_stage_id": origin, "to_stage_id": destination, "version": 3}
    db = MagicMock()
    db.scalars.return_value = [SimpleNamespace(id=identity)]
    monkeypatch.setattr(administration.service, "project", lambda _record: dict(row))

    def execute(query):
        requested = next(iter(query.compile().params.values()))
        return [(origin, "Por iniciar")] if origin in requested else [(destination, "Finalizada")]

    db.execute.side_effect = execute
    endpoints = {route.path: route.endpoint for route in administration.router.routes
                 if route.methods == {"GET"} and route.path.startswith(
                     "/api/v1/workflow-transitions")}
    listing = endpoints["/api/v1/workflow-transitions"](actor=None, db=db, limit=5)
    detail = endpoints["/api/v1/workflow-transitions/{identity}"](identity, None, db)
    assert listing["items"] == [detail]
    assert detail == {**row, "from_stage_name": "Por iniciar", "to_stage_name": "Finalizada"}
    assert "from_stage_name" not in row
    db.add.assert_not_called()
    db.commit.assert_not_called()


def test_audit_get_names_human_and_service_actors_without_changing_records():
    from app.models.collaboration import ServicePrincipal
    from app.models.identity import AuditEvent
    from app.routers.administration import audit_events

    actor, principal = uuid4(), uuid4()
    before = {"department_id": str(uuid4())}
    human = AuditEvent(id=uuid4(), actor_id=actor, actor_kind="human",
                       event_type="administration_changed", entity_type="users",
                       before_data=before, after_data={"version": 2})
    service = AuditEvent(id=uuid4(), actor_service_id=principal, actor_kind="service",
                         event_type="service_authenticated", entity_type="service_principals",
                         before_data={}, after_data={})
    db = MagicMock()
    db.scalars.return_value = [human, service]
    labels = {User: [(actor, "Ana Lopez")],
              ServicePrincipal: [(principal, "Repeticion autorizada")]}
    db.execute.side_effect = lambda query: labels.get(query.column_descriptions[0]["entity"], [])
    result = audit_events(SimpleNamespace(role="admin"), db, limit=5)
    assert result["next_cursor"] is None
    assert result["items"][0]["actor_name"] == "Ana Lopez"
    assert result["items"][1]["actor_service_name"] == "Repeticion autorizada"
    assert result["items"][1]["actor_kind"] == "service"
    assert human.before_data == before and "department_name" not in before
    assert not hasattr(human, "actor_name") and not hasattr(service, "actor_service_name")
    db.add.assert_not_called()
    db.flush.assert_not_called()
    db.commit.assert_not_called()


def test_audit_snapshots_resolve_typed_entities_nested_names_and_preserve_capture():
    from app.models.identity import Department, WorkflowStage

    person, department, stage = uuid4(), uuid4(), uuid4()
    snapshot = {"department_id": str(department), "updated_by": str(person),
                "transitions": [{"from_stage_id": str(stage)}]}
    rows = [{"entity_type": "users", "entity_id": str(person), "before_data": snapshot,
             "after_data": {"display_name": "Nombre capturado", "department_id": str(department)}}]
    original = deepcopy(rows)
    db = MagicMock()
    labels = {User: [(person, "Nombre actual")], Department: [(department, "Operaciones")],
              WorkflowStage: [(stage, "Revision")]}

    def execute(query):
        compiled = query.compile()
        assert "password_hash" not in str(compiled) and "ciphertext" not in str(compiled)
        assert any(isinstance(value, list) and value for value in compiled.params.values())
        return labels.get(query.column_descriptions[0]["entity"], [])

    db.execute.side_effect = execute
    result = read_labels.audit_labels(db, SimpleNamespace(role="admin"), rows)
    assert result[0]["entity_name"] == "Nombre capturado"
    assert result[0]["before_data"]["department_name"] == "Operaciones"
    assert result[0]["before_data"]["updated_by_name"] == "Nombre actual"
    assert result[0]["before_data"]["transitions"][0]["from_stage_name"] == "Revision"
    assert rows == original
    db.add.assert_not_called()
    db.flush.assert_not_called()
    db.commit.assert_not_called()


@pytest.mark.parametrize("role", ["gerente", "lider", "colaborador"])
def test_audit_names_never_expand_permissions_for_other_roles(role):
    from app.core.errors import CommandError

    db = MagicMock()
    with pytest.raises(CommandError):
        read_labels.audit_labels(db, SimpleNamespace(role=role), [{"actor_id": str(uuid4())}])
    db.execute.assert_not_called()
    db.get.assert_not_called()


def test_audit_unknown_entities_and_unavailable_names_do_not_trigger_arbitrary_queries():
    db = MagicMock()
    db.execute.return_value = []
    rows = [{"entity_type": "unregistered_table", "entity_id": str(uuid4()),
             "after_data": {"password_hash": "unchanged-private", "unknown_id": str(uuid4())}}]
    result = read_labels.audit_labels(db, SimpleNamespace(role="admin"), rows)
    assert result[0]["entity_name"] is None
    assert result[0]["after_data"] == rows[0]["after_data"]
    db.execute.assert_not_called()
    assert read_labels.audit_labels(db, SimpleNamespace(role="admin"), []) == []


def test_audit_unavailable_comments_keep_current_nonannulled_query_and_original_ids():
    from app.models.collaboration import Comment

    comment, department = uuid4(), uuid4()
    rows = [{"entity_type": "comments", "entity_id": str(comment),
             "after_data": {"parent_comment_id": str(comment), "department_ids": [str(department)],
                            "owner_id": str(uuid4())}}]
    db = MagicMock()
    db.execute.return_value = []
    result = read_labels.audit_labels(db, SimpleNamespace(role="admin"), rows)
    queries = [call.args[0] for call in db.execute.call_args_list]
    query = next(query for query in queries if query.column_descriptions[0]["entity"] is Comment)
    sql = str(query.compile())
    assert "current_revision" in sql and "annulled_at IS NULL" in sql
    assert "annulment IS false" in sql
    assert not any(query.column_descriptions[0]["entity"] is User for query in queries)
    assert result[0]["entity_name"] is None
    assert result[0]["after_data"]["parent_comment_name"] is None
    assert result[0]["after_data"]["department_names"] == [None]
    assert result[0]["after_data"]["parent_comment_id"] == str(comment)
    assert "owner_name" not in result[0]["after_data"]
    db.add.assert_not_called()
    db.commit.assert_not_called()
