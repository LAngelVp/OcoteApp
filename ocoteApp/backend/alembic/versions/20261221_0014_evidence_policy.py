import json

from alembic import op

revision = "20261221_0014"
down_revision = "20261221_0013"
branch_labels = None
depends_on = None

CODES = ["pdf", "png", "jpeg", "docx", "xlsx", "pptx", "csv", "txt"]
MIMES = ["application/pdf", "image/png", "image/jpeg",
         "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
         "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
         "application/vnd.openxmlformats-officedocument.presentationml.presentation",
         "text/csv", "text/plain"]


def upgrade():
    op.execute("""
        DO $$ DECLARE identity text; expression text; BEGIN
            SELECT conname,pg_get_expr(conbin,conrelid) INTO STRICT identity,expression
                FROM pg_constraint WHERE conrelid='public.system_settings'::regclass
                AND contype='c' AND pg_get_expr(conbin,conrelid) LIKE '%organization_name%'
                AND pg_get_expr(conbin,conrelid) NOT LIKE '%jsonb_typeof%';
            EXECUTE format('ALTER TABLE system_settings DROP CONSTRAINT %I',identity);
            EXECUTE format('ALTER TABLE system_settings ADD CONSTRAINT ck_f14_setting_key
                CHECK((%s) OR key=''evidence_allowed_types'')',expression);
            SELECT conname,pg_get_expr(conbin,conrelid) INTO STRICT identity,expression
                FROM pg_constraint WHERE conrelid='public.system_settings'::regclass
                AND contype='c' AND pg_get_expr(conbin,conrelid) LIKE '%jsonb_typeof%';
            EXECUTE format('ALTER TABLE system_settings DROP CONSTRAINT %I',identity);
            EXECUTE format('ALTER TABLE system_settings ADD CONSTRAINT ck_f14_setting_value
                CHECK(CASE WHEN key=''evidence_allowed_types'' THEN
                    jsonb_typeof(value)=''array'' AND jsonb_array_length(value) BETWEEN 1 AND 8
                    AND value <@ ''["pdf","png","jpeg","docx","xlsx","pptx","csv","txt"]''::jsonb
                ELSE (%s) END)',expression);
        END $$;
    """)
    op.execute("""
        DO $$ DECLARE identity text; BEGIN
            SELECT conname INTO STRICT identity FROM pg_constraint
                WHERE conrelid='public.evidence_files'::regclass AND contype='c'
                AND pg_get_expr(conbin,conrelid) LIKE '%media_type%';
            EXECUTE format('ALTER TABLE evidence_files DROP CONSTRAINT %I',identity);
        END $$;
    """)
    mime_literals = ",".join("'" + value + "'" for value in MIMES)
    op.execute(f"ALTER TABLE evidence_files ADD CONSTRAINT ck_f14_evidence_mime "
               f"CHECK(media_type IN ({mime_literals}))")
    op.execute("""
        DO $$ DECLARE expression text; BEGIN
            SELECT pg_get_expr(conbin,conrelid) INTO STRICT expression FROM pg_constraint
                WHERE conrelid='public.integration_configs'::regclass
                AND conname='ck_file_validation_config';
            ALTER TABLE integration_configs DROP CONSTRAINT ck_file_validation_config;
            EXECUTE format('ALTER TABLE integration_configs ADD CONSTRAINT
                ck_f14_integration_config
                CHECK((%s) OR (kind=''object_storage'' AND jsonb_typeof(config)=''object''
                    AND config ?& ARRAY[''endpoint'',''isolation_prefix'',
                        ''connect_timeout_seconds'',''read_timeout_seconds'',
                        ''allowed_mime'',''evidence_max_bytes'',
                        ''private_access_attested'',''approved_addresses'']
                    AND config->>''private_access_attested''=''true''
                    AND jsonb_typeof(config->''endpoint'')=''string''
                    AND config->>''endpoint''~''^https://''
                    AND jsonb_typeof(config->''isolation_prefix'')=''string''
                    AND length(config->>''isolation_prefix'') BETWEEN 1 AND 200
                    AND jsonb_typeof(config->''approved_addresses'')=''array''
                    AND jsonb_array_length(config->''approved_addresses'') BETWEEN 1 AND 32
                    AND jsonb_typeof(config->''allowed_mime'')=''array''
                    AND jsonb_array_length(config->''allowed_mime'') BETWEEN 1 AND 8
                    AND (config->>''evidence_max_bytes'')~''^[0-9]+$''
                    AND (config->>''evidence_max_bytes'')::numeric BETWEEN 1 AND 10485760
                    AND (config->>''connect_timeout_seconds'')~''^[0-9]+$''
                    AND (config->>''connect_timeout_seconds'')::numeric
                        BETWEEN 1 AND 10
                    AND (config->>''read_timeout_seconds'')~''^[0-9]+$''
                    AND (config->>''read_timeout_seconds'')::numeric
                        BETWEEN 1 AND 30))',expression);
        END $$;
    """)
    op.execute(f"""
        ALTER TABLE integration_configs ADD CONSTRAINT ck_f14_storage_mime CHECK(
            kind<>'object_storage' OR (jsonb_typeof(config->'allowed_mime')='array'
                AND jsonb_array_length(config->'allowed_mime') BETWEEN 1 AND 8
                AND config->'allowed_mime' <@ '{json.dumps(MIMES)}'::jsonb));
        CREATE FUNCTION guard_f14_evidence_policy() RETURNS trigger LANGUAGE plpgsql
        SET search_path=pg_catalog,public AS $$ DECLARE entries jsonb; BEGIN
            IF TG_TABLE_NAME='system_settings' THEN
                IF NEW.key<>'evidence_allowed_types' THEN RETURN NEW; END IF;
                entries:=NEW.value;
            ELSE
                IF NEW.kind<>'object_storage' THEN RETURN NEW; END IF;
                entries:=NEW.config->'allowed_mime';
            END IF;
            IF jsonb_typeof(entries) IS DISTINCT FROM 'array' THEN
                RAISE EXCEPTION 'F14_INVALID_TYPES' USING ERRCODE='23514';
            END IF;
            IF jsonb_array_length(entries)<>(SELECT count(DISTINCT value)
                FROM jsonb_array_elements(entries)) THEN
                RAISE EXCEPTION 'F14_DUPLICATE_TYPES' USING ERRCODE='23514';
            END IF;
            RETURN NEW;
        END $$;
        REVOKE ALL ON FUNCTION guard_f14_evidence_policy() FROM PUBLIC;
        CREATE TRIGGER guard_f14_setting BEFORE INSERT OR UPDATE ON system_settings
            FOR EACH ROW EXECUTE FUNCTION guard_f14_evidence_policy();
        CREATE TRIGGER guard_f14_storage BEFORE INSERT OR UPDATE ON integration_configs
            FOR EACH ROW EXECUTE FUNCTION guard_f14_evidence_policy();
        INSERT INTO system_settings(id,key,value)
            VALUES(gen_random_uuid(),'evidence_allowed_types','["pdf","png","jpeg"]'::jsonb)
            ON CONFLICT(key) DO NOTHING;
    """)


def downgrade():
    raise RuntimeError("Evidence policy requires approved fix-forward or isolated recovery")