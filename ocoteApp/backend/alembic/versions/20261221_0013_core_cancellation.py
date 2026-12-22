from alembic import op

revision = "20261221_0013"
down_revision = "20261130_0012"
branch_labels = None
depends_on = None


def upgrade():
    for table in ("annual_plans", "objectives", "tasks", "subtasks"):
        op.execute(f"""
            ALTER TABLE {table}
                ADD COLUMN cancelled_at TIMESTAMPTZ,
                ADD COLUMN cancelled_by UUID REFERENCES users(id) ON DELETE RESTRICT,
                ADD COLUMN cancel_reason TEXT,
                ADD CONSTRAINT ck_{table}_cancellation CHECK(
                    (cancelled_at IS NULL AND cancelled_by IS NULL AND cancel_reason IS NULL)
                    OR (cancelled_at IS NOT NULL AND cancelled_by IS NOT NULL
                        AND cancel_reason IS NOT NULL AND cancelled_at>=created_at
                        AND length(btrim(cancel_reason)) BETWEEN 10 AND 2000));
            CREATE INDEX ix_{table}_active ON {table}(id) WHERE cancelled_at IS NULL;
        """)
    op.execute("""
        ALTER TABLE task_history DROP CONSTRAINT ck_f9_history_type;
        ALTER TABLE task_history ADD CONSTRAINT ck_f13_history_type CHECK(event_type IN
            ('task_created','task_updated','stage_changed','assignment_changed',
             'due_date_changed','schedule_changed','subtask_created','subtask_updated',
             'subtask_completed','subtask_due_date_changed','subtask_schedule_changed',
             'evidence_added','dependency_changed','impediment_changed','metadata_changed',
             'comment_changed','recurrence_generated','task_cancelled','subtask_cancelled'));
        CREATE OR REPLACE FUNCTION protect_f3_core() RETURNS trigger
        LANGUAGE plpgsql SET search_path=pg_catalog,public AS $$ BEGIN
            IF TG_OP='DELETE' OR TG_TABLE_NAME='task_history' THEN
                RAISE EXCEPTION 'Operational history cannot be removed or edited'
                    USING ERRCODE='23514';
            END IF;
            IF (to_jsonb(OLD)->>'cancelled_at') IS NOT NULL THEN
                RAISE EXCEPTION 'Cancelled records are immutable' USING ERRCODE='23514';
            END IF;
            IF NEW.id<>OLD.id OR NEW.created_at<>OLD.created_at OR
               NEW.version<>OLD.version+1 OR NEW.updated_at<OLD.updated_at THEN
                RAISE EXCEPTION 'Invalid identity or version' USING ERRCODE='23514';
            END IF;
            IF TG_TABLE_NAME IN ('tasks','subtasks') THEN
                IF NEW.original_due_date<>OLD.original_due_date OR
                   OLD.completed_at IS NOT NULL OR NEW.created_by<>OLD.created_by THEN
                    RAISE EXCEPTION 'Original dates and completed work are immutable'
                        USING ERRCODE='23514';
                END IF;
                IF TG_TABLE_NAME='tasks' THEN
                    IF NEW.objective_id<>OLD.objective_id THEN
                        RAISE EXCEPTION 'Immutable parent' USING ERRCODE='23514';
                    END IF;
                ELSIF NEW.task_id<>OLD.task_id THEN
                    RAISE EXCEPTION 'Immutable parent' USING ERRCODE='23514';
                END IF;
            ELSIF TG_TABLE_NAME='annual_plans' THEN
                IF OLD.status='closed' OR NEW.created_by<>OLD.created_by OR
                   NOT (NEW.status=OLD.status OR (OLD.status='draft' AND NEW.status='active')
                        OR (OLD.status='active' AND NEW.status='closed')) OR
                   (OLD.activated_at IS NOT NULL AND NEW.activated_at<>OLD.activated_at) THEN
                    RAISE EXCEPTION 'Invalid plan transition' USING ERRCODE='23514';
                END IF;
            ELSIF TG_TABLE_NAME='objectives' THEN
                IF NEW.annual_plan_id<>OLD.annual_plan_id OR NEW.created_by<>OLD.created_by
                    OR (NEW.department_id<>OLD.department_id AND EXISTS(
                        SELECT 1 FROM tasks WHERE objective_id=OLD.id)) THEN
                    RAISE EXCEPTION 'Immutable objective parent' USING ERRCODE='23514';
                END IF;
            ELSIF TG_TABLE_NAME='due_date_requests' THEN
                IF OLD.status<>'pending' OR NEW.status='pending' OR
                   (to_jsonb(NEW)-ARRAY['updated_at','version','status','decided_by',
                       'decision_reason','decided_at']) IS DISTINCT FROM
                   (to_jsonb(OLD)-ARRAY['updated_at','version','status','decided_by',
                       'decision_reason','decided_at']) THEN
                    RAISE EXCEPTION 'Immutable request or terminal decision'
                        USING ERRCODE='23514';
                END IF;
            END IF;
            RETURN NEW;
        END $$;
        CREATE FUNCTION guard_f13_core() RETURNS trigger LANGUAGE plpgsql
        SET search_path=pg_catalog,public AS $$
        DECLARE plan_key uuid; objective_key uuid; task_key uuid; actor_role text;
                actor_department uuid; task_owner uuid; department uuid; BEGIN
            IF TG_TABLE_NAME='annual_plans' THEN plan_key:=NEW.id;
            ELSIF TG_TABLE_NAME='objectives' THEN
                plan_key:=NEW.annual_plan_id; objective_key:=NEW.id;
            ELSIF TG_TABLE_NAME='tasks' THEN
                objective_key:=NEW.objective_id; task_key:=NEW.id;
            ELSE
                task_key:=NEW.task_id;
                SELECT objective_id INTO STRICT objective_key FROM tasks WHERE id=task_key;
            END IF;
            IF plan_key IS NULL THEN
                SELECT annual_plan_id INTO STRICT plan_key FROM objectives WHERE id=objective_key;
            END IF;
            PERFORM 1 FROM annual_plans WHERE id=plan_key FOR UPDATE;
            IF objective_key IS NOT NULL AND TG_TABLE_NAME<>'objectives' THEN
                PERFORM 1 FROM objectives WHERE id=objective_key FOR UPDATE;
            END IF;
            IF TG_TABLE_NAME='subtasks' THEN
                PERFORM 1 FROM tasks WHERE id=task_key FOR UPDATE;
            END IF;
            IF (TG_TABLE_NAME<>'annual_plans' AND EXISTS(SELECT 1 FROM annual_plans
                    WHERE id=plan_key AND (cancelled_at IS NOT NULL OR status='closed')))
                OR (TG_TABLE_NAME IN ('tasks','subtasks') AND EXISTS(SELECT 1 FROM objectives
                    WHERE id=objective_key AND cancelled_at IS NOT NULL))
                OR (TG_TABLE_NAME IN ('tasks','subtasks') AND EXISTS(SELECT 1 FROM annual_plans
                    WHERE id=plan_key AND status<>'active'))
                OR (TG_TABLE_NAME='subtasks' AND EXISTS(SELECT 1 FROM tasks
                    WHERE id=task_key AND (cancelled_at IS NOT NULL OR completed_at IS NOT NULL)))
            THEN RAISE EXCEPTION 'F13_PARENT_CLOSED' USING ERRCODE='23514'; END IF;
            IF TG_OP='INSERT' THEN
                IF NEW.cancelled_at IS NOT NULL OR NEW.cancelled_by IS NOT NULL
                    OR NEW.cancel_reason IS NOT NULL THEN
                    RAISE EXCEPTION 'F13_CREATE_ACTIVE' USING ERRCODE='23514';
                END IF;
                RETURN NEW;
            END IF;
            IF OLD.cancelled_at IS NULL AND NEW.cancelled_at IS NOT NULL THEN
                IF (to_jsonb(NEW)-ARRAY['cancelled_at','cancelled_by','cancel_reason',
                        'version','updated_at']) IS DISTINCT FROM
                   (to_jsonb(OLD)-ARRAY['cancelled_at','cancelled_by','cancel_reason',
                        'version','updated_at']) THEN
                    RAISE EXCEPTION 'F13_CANCEL_ONLY' USING ERRCODE='23514';
                END IF;
                SELECT role,department_id INTO STRICT actor_role,actor_department
                    FROM users WHERE id=NEW.cancelled_by AND is_active;
                IF TG_TABLE_NAME IN ('annual_plans','objectives') THEN
                    IF actor_role NOT IN ('admin','gerente') THEN
                        RAISE EXCEPTION 'F13_FORBIDDEN' USING ERRCODE='23514';
                    END IF;
                ELSE
                    SELECT assignee_id INTO STRICT task_owner FROM tasks WHERE id=task_key;
                    SELECT department_id INTO STRICT department FROM objectives
                        WHERE id=objective_key;
                    IF actor_role<>'admin' AND NOT (
                        (actor_role='lider' AND actor_department IS NOT DISTINCT FROM department) OR
                        (TG_TABLE_NAME='subtasks' AND actor_role='colaborador'
                            AND task_owner=NEW.cancelled_by)) THEN
                        RAISE EXCEPTION 'F13_FORBIDDEN' USING ERRCODE='23514';
                    END IF;
                END IF;
                IF TG_TABLE_NAME='annual_plans' AND (
                    EXISTS(SELECT 1 FROM objectives WHERE annual_plan_id=NEW.id
                        AND cancelled_at IS NULL) OR
                    EXISTS(SELECT 1 FROM evaluations WHERE annual_plan_id=NEW.id)) THEN
                    RAISE EXCEPTION 'F13_LINKED_RECORDS' USING ERRCODE='23514';
                ELSIF TG_TABLE_NAME='objectives' AND (
                    EXISTS(SELECT 1 FROM tasks WHERE objective_id=NEW.id AND cancelled_at IS NULL)
                    OR EXISTS(SELECT 1 FROM evaluations WHERE annual_plan_id=NEW.annual_plan_id
                        AND department_id=NEW.department_id)) THEN
                    RAISE EXCEPTION 'F13_LINKED_RECORDS' USING ERRCODE='23514';
                ELSIF TG_TABLE_NAME IN ('tasks','subtasks') AND EXISTS(
                    SELECT 1 FROM evaluation_items i JOIN evaluations e ON e.id=i.evaluation_id
                    WHERE i.task_id=task_key
                        AND (TG_TABLE_NAME='subtasks' OR e.status='final')) THEN
                    RAISE EXCEPTION 'F13_FINAL_EVALUATION' USING ERRCODE='23514';
                END IF;
            END IF;
            RETURN NEW;
        END $$;
        CREATE FUNCTION audit_f13_cancellation() RETURNS trigger LANGUAGE plpgsql
        SET search_path=pg_catalog,public AS $$ BEGIN
            IF OLD.cancelled_at IS NULL AND NEW.cancelled_at IS NOT NULL THEN
                IF NOT EXISTS(SELECT 1 FROM audit_events a WHERE a.entity_type=TG_TABLE_NAME
                    AND a.entity_id=NEW.id AND a.actor_id=NEW.cancelled_by
                    AND a.after_data->>'version'=NEW.version::text
                    AND a.after_data->>'reason'=NEW.cancel_reason
                    AND a.created_at>=transaction_timestamp()) THEN
                    RAISE EXCEPTION 'F13_AUDIT_REQUIRED' USING ERRCODE='23514';
                END IF;
                IF TG_TABLE_NAME IN ('tasks','subtasks') AND NOT EXISTS(
                    SELECT 1 FROM task_history h WHERE
                        h.task_id=CASE WHEN TG_TABLE_NAME='tasks' THEN NEW.id
                            ELSE (to_jsonb(NEW)->>'task_id')::uuid END
                        AND h.subtask_id IS NOT DISTINCT FROM
                            CASE WHEN TG_TABLE_NAME='subtasks' THEN NEW.id ELSE NULL END
                        AND h.event_type=CASE WHEN TG_TABLE_NAME='tasks'
                            THEN 'task_cancelled' ELSE 'subtask_cancelled' END
                        AND h.actor_id=NEW.cancelled_by AND h.reason=NEW.cancel_reason
                        AND h.after_data->>'version'=NEW.version::text
                        AND h.created_at>=transaction_timestamp()) THEN
                    RAISE EXCEPTION 'F13_HISTORY_REQUIRED' USING ERRCODE='23514';
                END IF;
            END IF;
            RETURN NULL;
        END $$;
        CREATE OR REPLACE FUNCTION guard_f9_completion() RETURNS trigger LANGUAGE plpgsql
        SET search_path=pg_catalog,public AS $$ BEGIN
            IF OLD.completed_at IS NULL AND NEW.completed_at IS NOT NULL THEN
                PERFORM 1 FROM annual_plans p JOIN objectives o ON o.annual_plan_id=p.id
                    WHERE o.id=NEW.objective_id FOR UPDATE OF p;
                IF EXISTS(SELECT 1 FROM task_dependencies d JOIN tasks t
                    ON t.id=d.predecessor_task_id WHERE d.successor_task_id=NEW.id
                        AND d.active AND t.cancelled_at IS NULL AND t.completed_at IS NULL) THEN
                    RAISE EXCEPTION 'PENDING_PREDECESSORS' USING ERRCODE='23514';
                END IF;
                IF EXISTS(SELECT 1 FROM task_impediments
                    WHERE task_id=NEW.id AND closed_at IS NULL) THEN
                    RAISE EXCEPTION 'OPEN_IMPEDIMENTS' USING ERRCODE='23514';
                END IF;
            END IF;
            RETURN NEW;
        END $$;
        REVOKE ALL ON FUNCTION guard_f13_core(),audit_f13_cancellation() FROM PUBLIC;
    """)
    for table in ("annual_plans", "objectives", "tasks", "subtasks"):
        op.execute(f"""
            CREATE TRIGGER a_f13_{table} BEFORE INSERT OR UPDATE ON {table}
                FOR EACH ROW EXECUTE FUNCTION guard_f13_core();
            CREATE CONSTRAINT TRIGGER z_f13_{table} AFTER UPDATE ON {table}
                DEFERRABLE INITIALLY DEFERRED FOR EACH ROW
                EXECUTE FUNCTION audit_f13_cancellation();
        """)


def downgrade():
    raise RuntimeError("Cancellation history requires approved fix-forward or isolated recovery")