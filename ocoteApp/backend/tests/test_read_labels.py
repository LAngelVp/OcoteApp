from types import SimpleNamespace
from unittest.mock import MagicMock
from uuid import uuid4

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
