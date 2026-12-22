import os
import re
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

import pytest
from alembic.config import Config
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from alembic import command
from app.core.errors import CommandError
from app.models.identity import User
from app.models.operations import AnnualPlan, Objective, Subtask, Task
from app.schemas.operations import Cancellation, ObjectiveUpdate, SubtaskCancellation
from app.services import operations

pytestmark = pytest.mark.skipif(
    os.environ.get("OCOTE_RUN_PG_TESTS") != "1",
    reason="Explicit F13 disposable PostgreSQL authorization required; PG0 only",
)


@pytest.fixture(scope="module")
def f13_database():
    dsn = os.environ.get("OCOTE_F13_TEST_DSN")
    if not dsn:
        pytest.skip("Explicit newly approved disposable migrator DSN required")
    url = make_url(dsn)
    if (url.host != "127.0.0.1" or url.username != "ocote_migrador"
            or not re.fullmatch(r"ocote_f2_test_[0-9a-f]{32}", url.database or "")):
        pytest.fail("F13 destination must be a fresh loopback UUID database owned by migrator")
    engine = create_engine(url, hide_parameters=True, connect_args={
        "options": "-c timezone=UTC -c lock_timeout=5000 -c statement_timeout=60000",
        "connect_timeout": 5,
    })
    config = Config(str(Path(__file__).parents[1] / "alembic.ini"))
    config.set_main_option("script_location", str(Path(__file__).parents[1] / "alembic"))
    ids = {key: uuid4() for key in ("department", "other_department", "admin", "collaborator",
                                   "priority", "stage", "plan", "objective", "task")}
    children = [uuid4() for _index in range(3)]
    try:
        with engine.connect() as connection:
            if connection.scalar(text(
                "SELECT count(*) FROM pg_tables WHERE schemaname='public'"
            )):
                pytest.fail("F13 requires a fresh disposable database, never an existing dataset")
            connection.commit()
            config.attributes.update(connection=connection, expected_database=url.database)
            command.upgrade(config, "20261130_0012")
        with engine.begin() as connection:
            for key in ("department", "other_department"):
                connection.execute(text("INSERT INTO departments(id,code,name) VALUES(:id,:code,"
                                        "'Synthetic F13')"),
                                   {"id": ids[key], "code": "f13_" + ids[key].hex})
            for key, role in (("admin", "admin"), ("collaborator", "colaborador")):
                connection.execute(text("INSERT INTO users(id,department_id,email,display_name,"
                    "password_hash,role) VALUES(:id,:department,:email,'Synthetic F13',"
                    "'$argon2id$synthetic-only',:role)"), {"id": ids[key],
                    "department": ids["department"], "email": key + "@f13.invalid", "role": role})
            connection.execute(text("INSERT INTO horizon_types(id,code,name,position,is_active) "
                "VALUES(:id,'annual','Annual',0,true)"), {"id": uuid4()})
            connection.execute(text("INSERT INTO priorities(id,code,name,position,is_active) "
                "VALUES(:id,'normal','Normal',0,true)"), {"id": ids["priority"]})
            connection.execute(text("INSERT INTO workflow_stages(id,code,name,position,kind,"
                "is_initial) VALUES(:id,'f13_open','Open',0,'open',true)"), {"id": ids["stage"]})
            connection.execute(text("INSERT INTO system_settings(id,key,value,updated_by) "
                "VALUES(:id,'organization_timezone','\"UTC\"'::jsonb,:actor)"),
                               {"id": uuid4(), "actor": ids["admin"]})
            connection.execute(text("INSERT INTO annual_plans(id,title,horizon_type,start_date,"
                "due_date,status,created_by,activated_at) VALUES(:plan,'Synthetic F13','annual',"
                "'2026-01-01','2028-01-01','active',:admin,clock_timestamp())"), ids)
            connection.execute(text("INSERT INTO objectives(id,annual_plan_id,department_id,"
                "title,horizon_type,start_date,due_date,created_by) VALUES(:objective,:plan,"
                ":department,'Synthetic F13','annual','2026-01-01','2028-01-01',:admin)"), ids)
            connection.execute(text("INSERT INTO tasks(id,objective_id,assignee_id,created_by,"
                "stage_id,priority_id,title,start_date,original_due_date,due_date) VALUES(:task,"
                ":objective,:collaborator,:admin,:stage,:priority,'Synthetic F13','2026-01-01',"
                "'2028-01-01','2028-01-01')"), ids)
            for index, identity in enumerate(children):
                connection.execute(text("INSERT INTO subtasks(id,task_id,title,start_date,"
                    "original_due_date,due_date,status,completed_at,created_by) VALUES(:id,:task,"
                    "'Synthetic F13','2026-01-01','2028-01-01','2028-01-01',:status,"
                    "CASE WHEN :done THEN clock_timestamp() ELSE NULL END,:admin)"),
                    {**ids, "id": identity, "status": "completed" if index == 0 else "pending",
                     "done": index == 0})
        tables = ("annual_plans", "objectives", "tasks", "subtasks")

        def snapshot(connection):
            return {table: [{key: value for key, value in row.items()
                            if key not in {"cancelled_at", "cancelled_by", "cancel_reason"}}
                           for row in connection.scalars(text(
                               f"SELECT to_jsonb(record) FROM {table} record ORDER BY id"))]
                    for table in tables}

        with engine.connect() as connection:
            before = snapshot(connection)
            connection.commit()
            config.attributes.update(connection=connection, expected_database=url.database)
            command.upgrade(config, "20261221_0013")
            assert snapshot(connection) == before
            assert connection.scalar(text("SELECT version_num FROM alembic_version")) == (
                "20261221_0013")
            assert not connection.scalar(text(
                "SELECT has_table_privilege('ocote_runtime','tasks','DELETE')"))
            connection.commit()
            command.upgrade(config, "head")
            assert snapshot(connection) == before
        yield engine, ids, children
    finally:
        engine.dispose()


@pytest.fixture
def f13_session(f13_database):
    engine, ids, children = f13_database
    with engine.connect() as connection:
        transaction = connection.begin()
        session = Session(bind=connection)
        try:
            yield session, ids, children
        finally:
            session.close()
            transaction.rollback()


def test_postgres_0012_0013_noop_cancellation_and_exact_rn03(f13_session):
    db, ids, children = f13_session
    actor = db.get(User, ids["collaborator"])
    task = db.get(Task, ids["task"])
    request = SimpleNamespace(state=SimpleNamespace(request_id=str(uuid4())))
    assert operations.task_view(db, task, actor)["progress_percent"] == 33.33
    child = db.get(Subtask, children[1])
    result = operations.cancel_record(db, actor, Subtask, child.id,
        SubtaskCancellation(expected_version=child.version, expected_task_version=task.version,
                            reason="Synthetic F13 justified cancellation"), request)
    assert result["task"]["progress_percent"] == 50
    assert result["task"]["pending_closure"] is False
    db.execute(text("SET CONSTRAINTS ALL IMMEDIATE"))
    assert db.scalar(text("SELECT count(*) FROM task_history WHERE event_type='subtask_cancelled'"))
    with pytest.raises(CommandError) as error:
        operations.cancel_record(db, actor, Task, task.id,
            Cancellation(expected_version=task.version, reason="Synthetic F13 forbidden"), request)
    assert error.value.status == 403


def test_postgres_originals_history_delete_and_missing_audit_are_protected(f13_session):
    db, ids, _children = f13_session
    statements = [
        "DELETE FROM tasks WHERE id=:task",
        "UPDATE tasks SET original_due_date='2027-12-31',version=version+1 WHERE id=:task",
        "UPDATE tasks SET cancelled_at=clock_timestamp(),cancelled_by=:admin,"
        "cancel_reason='Synthetic F13 missing audit',version=version+1 WHERE id=:task",
    ]
    for statement in statements:
        with pytest.raises(IntegrityError):
            with db.begin_nested():
                db.execute(text(statement), ids)
                db.execute(text("SET CONSTRAINTS ALL IMMEDIATE"))
    assert db.get(Task, ids["task"]).cancelled_at is None


def test_postgres_department_with_historical_tasks_and_core_cancellation(f13_session):
    db, ids, _children = f13_session
    actor = db.get(User, ids["admin"])
    request = SimpleNamespace(state=SimpleNamespace(request_id=str(uuid4())))
    objective = db.get(Objective, ids["objective"])
    with pytest.raises(CommandError) as error:
        operations.update_planning(db, actor, objective,
            ObjectiveUpdate(expected_version=objective.version, title=objective.title,
                description=objective.description, department_id=ids["other_department"]),
            request, "objective_updated")
    assert error.value.status == 409
    task = db.get(Task, ids["task"])
    task_body = Cancellation(
        expected_version=task.version, reason="Synthetic F13 task cancellation")
    operations.cancel_record(db, actor, Task, task.id, task_body, request)
    operations.cancel_record(db, actor, Objective, objective.id,
        Cancellation(expected_version=objective.version,
                     reason="Synthetic F13 objective cancellation"), request)
    plan = db.get(AnnualPlan, ids["plan"])
    plan_body = Cancellation(
        expected_version=plan.version, reason="Synthetic F13 plan cancellation")
    operations.cancel_record(db, actor, AnnualPlan, plan.id, plan_body, request)
    db.execute(text("SET CONSTRAINTS ALL IMMEDIATE"))
    assert task.cancelled_at and objective.cancelled_at and plan.cancelled_at
    with pytest.raises(IntegrityError):
        with db.begin_nested():
            db.execute(text("UPDATE task_history SET reason='Changed history'"))
    assert task.original_due_date.year == 2028