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
