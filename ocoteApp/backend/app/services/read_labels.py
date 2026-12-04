from uuid import UUID

from sqlalchemy import case, func, literal, select

from app.models.identity import User
from app.models.operations import Objective, Task


def user_labels(db, rows, field, query):
    identities = {UUID(str(row[field])) for row in rows if row.get(field)}
    if not identities:
        return rows
    users = db.scalars(query.where(User.id.in_(identities)))
    names = {str(user.id): user.display_name for user in users}
    prefix = field.removesuffix("_id")
    return [{**row, prefix + "_name": names.get(str(row.get(field)))} for row in rows]


def task_actors(db, task, rows, field):
    if not rows or not any(row.get(field) for row in rows):
        return rows
    from app.services.collaboration import readers_query

    objective = db.get(Objective, task.objective_id)
    return user_labels(db, rows, field, readers_query(task, objective))


def workflow_labels(db, rows):
    from app.models.identity import WorkflowStage

    result = rows
    for field in ("from_stage_id", "to_stage_id"):
        result = related_names(db, result, field, WorkflowStage, WorkflowStage.name)
    return result


def history_labels(db, user, task, rows):
    from sqlalchemy.orm import aliased

    from app.models.collaboration import (
        Comment,
        CommentRevision,
        CustomFieldDefinition,
        CustomFieldOption,
        JobRun,
        RecurrenceOccurrence,
        RecurrenceSchedule,
        ServicePrincipal,
        Tag,
        TaskImpediment,
        Template,
        TemplateVersion,
    )
    from app.models.identity import Department, Priority, WorkflowStage, WorkflowTransition
    from app.models.operations import AnnualPlan, DueDateRequest, EvidenceFile, Subtask, TaskHistory
    from app.services.collaboration import applicable, readers_query
    from app.services.operations import scope

    if not rows:
        return rows
    objective = db.get(Objective, task.objective_id)
    allowed_tasks = scope(select(Task.id), Task, user)
    allowed_objectives = (
        select(Task.objective_id).where(Task.id.in_(allowed_tasks))
        if user.role == "colaborador" else scope(select(Objective.id), Objective, user)
    )
    people = ("actor_id", "assignee_id", "uploaded_by", "requested_by", "decided_by",
              "created_by", "updated_by", "author_id", "owner_user_id", "assigned_by",
              "mentioned_user_id")
    definitions = select(CustomFieldDefinition.id).where(
        applicable(CustomFieldDefinition, objective.department_id),
        CustomFieldDefinition.entity_type == "task",
    )
    origin, destination = aliased(WorkflowStage), aliased(WorkflowStage)
    specs = [
        (people, User,
         readers_query(task, objective).with_only_columns(User.id, User.display_name)),
        (("stage_id", "from_stage_id", "to_stage_id", "required_stage_ids"), WorkflowStage,
         select(WorkflowStage.id, WorkflowStage.name)),
        (("priority_id",), Priority, select(Priority.id, Priority.name)),
        (("transition_id",), WorkflowTransition, select(
            WorkflowTransition.id, func.concat(origin.name, " a ", destination.name)
         ).join(origin, WorkflowTransition.from_stage_id == origin.id)
         .join(destination, WorkflowTransition.to_stage_id == destination.id)),
        (("objective_id",), Objective,
         select(Objective.id, Objective.title).where(Objective.id.in_(allowed_objectives))),
        (("annual_plan_id", "plan_id"), AnnualPlan, select(AnnualPlan.id, AnnualPlan.title).where(
            AnnualPlan.id.in_(select(Objective.annual_plan_id).where(
                Objective.id.in_(allowed_objectives))))),
        (("task_id", "predecessor_task_id", "successor_task_id"), Task,
         select(Task.id, Task.title).where(Task.id.in_(allowed_tasks))),
        (("subtask_id",), Subtask,
         select(Subtask.id, Subtask.title).where(Subtask.task_id == task.id)),
        (("evidence_id", "evidence_ids"), EvidenceFile, select(
            EvidenceFile.id, EvidenceFile.original_name).where(EvidenceFile.task_id == task.id)),
        (("tag_id", "tag_ids"), Tag,
         select(Tag.id, Tag.label).where(applicable(Tag, objective.department_id))),
        (("definition_id", "field_id"), CustomFieldDefinition, select(
            CustomFieldDefinition.id, CustomFieldDefinition.label
         ).where(CustomFieldDefinition.id.in_(definitions))),
        (("option_id", "option_ids"), CustomFieldOption, select(
            CustomFieldOption.id, CustomFieldOption.label
         ).where(CustomFieldOption.definition_id.in_(definitions))),
        (("comment_id", "parent_comment_id"), Comment, select(Comment.id, CommentRevision.body)
         .join(CommentRevision, (CommentRevision.comment_id == Comment.id)
               & (CommentRevision.revision_no == Comment.current_revision))
         .where(Comment.task_id == task.id, Comment.annulled_at.is_(None),
                CommentRevision.annulment.is_(False))),
        (("impediment_id",), TaskImpediment, select(
            TaskImpediment.id, TaskImpediment.reason).where(TaskImpediment.task_id == task.id)),
        (("date_request_id", "due_date_request_id"), DueDateRequest, select(
            DueDateRequest.id, literal("Solicitud de cambio de fecha")
         ).where(DueDateRequest.task_id == task.id)),
        (("template_version_id",), TemplateVersion, select(TemplateVersion.id, Template.name)
         .join(Template, TemplateVersion.template_id == Template.id)
         .where(applicable(Template, objective.department_id), Template.entity_type == "task")),
        (("schedule_id",), RecurrenceSchedule, select(RecurrenceSchedule.id, Template.name)
         .join(TemplateVersion, RecurrenceSchedule.template_version_id == TemplateVersion.id)
         .join(Template, TemplateVersion.template_id == Template.id)
         .where(applicable(Template, objective.department_id),
                RecurrenceSchedule.id.in_(select(RecurrenceOccurrence.schedule_id).where(
                    RecurrenceOccurrence.task_id == task.id)))),
        (("job_id",), JobRun, select(JobRun.id, literal("Ejecucion de repeticion"))
         .where(JobRun.id.in_(select(RecurrenceOccurrence.job_id).where(
             RecurrenceOccurrence.task_id == task.id)))),
        (("actor_service_id", "service_principal_id"), ServicePrincipal,
         select(ServicePrincipal.id, ServicePrincipal.name).where(
             ServicePrincipal.id.in_(select(TaskHistory.actor_service_id).where(
                 TaskHistory.task_id == task.id)))),
        (("department_id",), Department, select(Department.id, Department.name).where(
            Department.id == objective.department_id)),
    ]
    return _reference_labels(db, rows, specs)


def _reference_labels(db, rows, specs, *, entities=False):
    from app.models.identity import WorkflowStage

    nodes = []

    def copy(value, context=""):
        if isinstance(value, dict):
            result = {key: copy(item, key) for key, item in value.items()}
            nodes.append((result, context))
            return result
        return [copy(item, context) for item in value] if isinstance(value, list) else value

    result = [copy(row) for row in rows]
    names = {}
    for fields, model, query in specs:
        identities = set()
        for node, context in nodes:
            values = [node.get(field) for field in fields]
            if model is WorkflowStage and context == "stage_rules":
                values.append(node.get("id"))
            if entities and node.get("entity_type") == model.__tablename__:
                values.append(node.get("entity_id"))
            for value in values:
                for identity in value if isinstance(value, list) else [value]:
                    try:
                        identities.add(UUID(str(identity)))
                    except (ValueError, TypeError, AttributeError):
                        pass
        if not identities:
            continue
        labels = {str(identity): label for identity, label in db.execute(
            query.where(model.id.in_(identities)))}
        names.update({field: labels for field in fields})
        if model is WorkflowStage:
            names["stage_rules"] = labels
        if entities:
            names["entity:" + model.__tablename__] = labels
    for node, context in nodes:
        for field, labels in names.items():
            if field == "stage_rules" or field.startswith("entity:") or field not in node:
                continue
            plural = field.endswith("_ids")
            prefix = field.removesuffix("_ids" if plural else "_id")
            value = node[field]
            name_field = prefix + ("_names" if plural else "_name")
            node[name_field] = node.get(name_field) or (
                [labels.get(str(identity)) for identity in value] if isinstance(value, list)
                else labels.get(str(value))
            )
        if context == "stage_rules":
            node["name"] = node.get("name") or names.get("stage_rules", {}).get(str(node.get("id")))
        if entities and "entity_id" in node:
            captured = [node.get(snapshot) for snapshot in ("after_data", "before_data")]
            captured_name = next((snapshot[field] for snapshot in captured
                                  if isinstance(snapshot, dict)
                                  for field in ("display_name", "title", "name", "label")
                                  if isinstance(snapshot.get(field), str) and snapshot[field]),
                                 None)
            node["entity_name"] = node.get("entity_name") or captured_name or names.get(
                "entity:" + str(node.get("entity_type")), {}
            ).get(str(node.get("entity_id")))
    return result


def audit_labels(db, actor, rows):
    from sqlalchemy.orm import aliased

    from app.models.collaboration import (
        Comment,
        CommentRevision,
        CustomFieldDefinition,
        CustomFieldOption,
        ServicePrincipal,
        Tag,
        Template,
        TemplateVersion,
    )
    from app.models.enterprise import CalendarConfig
    from app.models.identity import (
        Department,
        HorizonType,
        Priority,
        WorkflowStage,
        WorkflowTransition,
    )
    from app.models.integrations import (
        APIKey,
        ExternalIdentity,
        SSOTransaction,
        WebhookSubscription,
    )
    from app.models.operations import AnnualPlan, EvidenceFile, Subtask
    from app.models.platform import IntegrationConfig
    from app.services.operations import permit

    permit(actor, "admin")
    if not rows:
        return rows
    origin, destination = aliased(WorkflowStage), aliased(WorkflowStage)
    people = ("actor_id", "user_id", "assignee_id", "uploaded_by", "requested_by", "decided_by",
              "created_by", "updated_by", "author_id", "owner_user_id", "assigned_by",
              "mentioned_user_id", "responsible_user_id", "initiating_user_id")
    specs = [
        (people, User, select(User.id, User.display_name)),
        (("actor_service_id", "service_principal_id"), ServicePrincipal,
         select(ServicePrincipal.id, ServicePrincipal.name)),
        (("department_id", "department_ids"), Department, select(Department.id, Department.name)),
        (("stage_id", "from_stage_id", "to_stage_id", "required_stage_ids"), WorkflowStage,
         select(WorkflowStage.id, WorkflowStage.name)),
        (("priority_id",), Priority, select(Priority.id, Priority.name)),
        (("horizon_type_id",), HorizonType, select(HorizonType.id, HorizonType.name)),
        (("transition_id",), WorkflowTransition, select(
            WorkflowTransition.id, func.concat(origin.name, " a ", destination.name)
         ).join(origin, WorkflowTransition.from_stage_id == origin.id)
         .join(destination, WorkflowTransition.to_stage_id == destination.id)),
        (("annual_plan_id", "plan_id"), AnnualPlan, select(AnnualPlan.id, AnnualPlan.title)),
        (("objective_id",), Objective, select(Objective.id, Objective.title)),
        (("task_id", "predecessor_task_id", "successor_task_id"), Task,
         select(Task.id, Task.title)),
        (("subtask_id",), Subtask, select(Subtask.id, Subtask.title)),
        (("evidence_id", "evidence_ids"), EvidenceFile, select(
            EvidenceFile.id, EvidenceFile.original_name)),
        (("definition_id", "field_id"), CustomFieldDefinition,
         select(CustomFieldDefinition.id, CustomFieldDefinition.label)),
        (("option_id", "option_ids"), CustomFieldOption,
         select(CustomFieldOption.id, CustomFieldOption.label)),
        (("tag_id", "tag_ids"), Tag, select(Tag.id, Tag.label)),
        (("template_id",), Template, select(Template.id, Template.name)),
        (("template_version_id",), TemplateVersion, select(TemplateVersion.id, Template.name)
         .join(Template, TemplateVersion.template_id == Template.id)),
        (("calendar_id",), CalendarConfig, select(CalendarConfig.id, CalendarConfig.name)),
        (("integration_id", "integration_config_id", "storage_config_id"), IntegrationConfig,
         select(IntegrationConfig.id, IntegrationConfig.name)),
        (("api_key_id",), APIKey, select(APIKey.id, APIKey.name)),
        (("external_identity_id",), ExternalIdentity, select(ExternalIdentity.id, User.display_name)
         .join(User, ExternalIdentity.user_id == User.id)),
        (("transaction_id",), SSOTransaction, select(SSOTransaction.id, IntegrationConfig.name)
         .join(IntegrationConfig, SSOTransaction.integration_id == IntegrationConfig.id)),
        (("subscription_id",), WebhookSubscription, select(
            WebhookSubscription.id, IntegrationConfig.name
         ).join(IntegrationConfig, WebhookSubscription.integration_id == IntegrationConfig.id)),
        (("comment_id", "parent_comment_id"), Comment, select(Comment.id, CommentRevision.body)
         .join(CommentRevision, (CommentRevision.comment_id == Comment.id)
               & (CommentRevision.revision_no == Comment.current_revision))
         .where(Comment.annulled_at.is_(None), CommentRevision.annulment.is_(False))),
    ]
    return _reference_labels(db, rows, specs, entities=True)


def dependency_labels(db, user, rows):
    from app.services.operations import scope

    identities = {
        UUID(str(row[field]))
        for row in rows
        for field in ("predecessor_task_id", "successor_task_id")
    }
    if not identities:
        return rows
    query = scope(select(Task.id, Task.title), Task, user).where(Task.id.in_(identities))
    titles = {str(identity): title for identity, title in db.execute(query)}
    return [
        {
            **row,
            **{
                field.removesuffix("_id") + "_title": titles.get(str(row[field]))
                for field in ("predecessor_task_id", "successor_task_id")
            },
        }
        for row in rows
    ]


def vault_labels(db, rows):
    from app.models.collaboration import ServicePrincipal
    from app.models.platform import DeploymentInstance, IntegrationConfig

    result = user_labels(db, rows, "owner_id", select(User))
    service_name = func.coalesce(
        IntegrationConfig.name,
        case(
            (IntegrationConfig.kind == "local_storage", "Almacenamiento privado local"),
            (IntegrationConfig.kind == "clamav", "Revision de archivos con ClamAV"),
            (IntegrationConfig.kind == "windows_defender", "Revision con Windows Defender"),
            else_="Servicio configurado",
        ),
    )
    result = related_names(db, result, "owner_id", IntegrationConfig, service_name)
    result = related_names(db, result, "owner_id", ServicePrincipal, ServicePrincipal.name)
    return related_names(db, result, "owner_id", DeploymentInstance, literal("Instalacion OCOTE"))


def related_names(db, rows, field, model, name_column):
    prefix = field.removesuffix("_id")
    identities = {
        UUID(str(row[field])) for row in rows if row.get(field) and not row.get(prefix + "_name")
    }
    if not identities:
        return rows
    names = {
        str(identity): name
        for identity, name in db.execute(
            select(model.id, name_column).where(model.id.in_(identities)),
        )
    }
    return [
        {**row, prefix + "_name": row.get(prefix + "_name") or names.get(str(row.get(field)))}
        for row in rows
    ]


def integration_labels(db, rows):
    from app.models.collaboration import ServicePrincipal
    from app.models.integrations import WebhookSubscription
    from app.models.platform import IntegrationConfig

    result = rows
    for field, model, column in (
        ("integration_id", IntegrationConfig, IntegrationConfig.name),
        ("user_id", User, User.display_name),
        ("owner_user_id", User, User.display_name),
        ("service_principal_id", ServicePrincipal, ServicePrincipal.name),
    ):
        result = related_names(db, result, field, model, column)
    identities = {UUID(str(row["subscription_id"])) for row in rows if row.get("subscription_id")}
    if identities:
        names = {
            str(identity): name
            for identity, name in db.execute(
                select(WebhookSubscription.id, IntegrationConfig.name)
                .join(IntegrationConfig, WebhookSubscription.integration_id == IntegrationConfig.id)
                .where(WebhookSubscription.id.in_(identities)),
            )
        }
        result = [
            {**row, "subscription_name": names.get(str(row.get("subscription_id")))}
            for row in result
        ]
    return result
