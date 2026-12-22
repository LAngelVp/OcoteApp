import json

from alembic import op

revision = "20261221_0015"
down_revision = "20261221_0014"
branch_labels = None
depends_on = None

CODES = ["pdf", "png", "jpeg", "docx", "xlsx", "pptx", "csv", "txt", "webp", "gif", "tiff",
         "odt", "ods", "odp", "md", "rtf", "log", "tsv", "json", "yaml", "xml"]
MIMES = ["application/pdf", "image/png", "image/jpeg",
         "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
         "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
         "application/vnd.openxmlformats-officedocument.presentationml.presentation",
         "text/csv", "text/plain", "image/webp", "image/gif", "image/tiff",
         "application/vnd.oasis.opendocument.text",
         "application/vnd.oasis.opendocument.spreadsheet",
         "application/vnd.oasis.opendocument.presentation", "text/markdown", "application/rtf",
         "text/x-log", "text/tab-separated-values", "application/json", "application/yaml",
         "application/xml"]


def upgrade():
    op.execute(f"""
        DO $$ DECLARE expression text; BEGIN
            SELECT pg_get_expr(conbin,conrelid) INTO STRICT expression FROM pg_constraint
                WHERE conrelid='public.system_settings'::regclass
                AND conname='ck_f14_setting_value';
            ALTER TABLE system_settings DROP CONSTRAINT ck_f14_setting_value;
            EXECUTE format('ALTER TABLE system_settings ADD CONSTRAINT ck_f15_setting_value
                CHECK(CASE WHEN key=''evidence_allowed_types'' THEN
                    jsonb_typeof(value)=''array'' AND jsonb_array_length(value) BETWEEN 1 AND 21
                    AND value <@ ''{json.dumps(CODES)}''::jsonb
                ELSE (%s) END)',expression);
        END $$;
        ALTER TABLE evidence_files DROP CONSTRAINT ck_f14_evidence_mime;
        ALTER TABLE evidence_files ADD CONSTRAINT ck_f15_evidence_mime
            CHECK(media_type IN ({','.join("'" + value + "'" for value in MIMES)}));
    """)
    op.execute("""
        DO $$ DECLARE expression text; BEGIN
            SELECT pg_get_expr(conbin,conrelid) INTO STRICT expression FROM pg_constraint
                WHERE conrelid='public.integration_configs'::regclass
                AND conname='ck_f14_integration_config';
            ALTER TABLE integration_configs DROP CONSTRAINT ck_f14_integration_config;
            EXECUTE format('ALTER TABLE integration_configs ADD CONSTRAINT ck_f15_integration_config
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
                    AND jsonb_array_length(config->''allowed_mime'') BETWEEN 1 AND 21
                    AND (config->>''evidence_max_bytes'')~''^[0-9]+$''
                    AND (config->>''evidence_max_bytes'')::numeric BETWEEN 1 AND 10485760
                    AND (config->>''connect_timeout_seconds'')~''^[0-9]+$''
                    AND (config->>''connect_timeout_seconds'')::numeric BETWEEN 1 AND 10
                    AND (config->>''read_timeout_seconds'')~''^[0-9]+$''
                    AND (config->>''read_timeout_seconds'')::numeric
                        BETWEEN 1 AND 30))',expression);
        END $$;
        ALTER TABLE integration_configs DROP CONSTRAINT ck_f14_storage_mime;
    """)
    op.execute(f"""
        ALTER TABLE integration_configs ADD CONSTRAINT ck_f15_storage_mime CHECK(
            kind<>'object_storage' OR (jsonb_typeof(config->'allowed_mime')='array'
                AND jsonb_array_length(config->'allowed_mime') BETWEEN 1 AND 21
                AND config->'allowed_mime' <@ '{json.dumps(MIMES)}'::jsonb));
    """)


def downgrade():
    raise RuntimeError("Evidence catalog requires approved fix-forward or isolated recovery")