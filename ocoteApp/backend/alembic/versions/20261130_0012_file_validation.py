from alembic import op

revision = "20261130_0012"
down_revision = "20261126_0011"
branch_labels = None
depends_on = None


def extend_check(old, new, expression):
    escaped = expression.replace("'", "''")
    op.execute(f"""
        DO $$ DECLARE previous_expression text; BEGIN
            SELECT pg_get_expr(conbin,conrelid) INTO STRICT previous_expression
                FROM pg_constraint WHERE conrelid='public.integration_configs'::regclass
                AND conname='{old}' AND contype='c';
            ALTER TABLE integration_configs DROP CONSTRAINT {old};
            EXECUTE format('ALTER TABLE integration_configs ADD CONSTRAINT {new}
                CHECK((%s) OR ({escaped}))',previous_expression);
        END $$;
    """)


def upgrade():
    extend_check("ck_f12_integration_kind", "ck_file_validation_kind",
                 "kind IN ('windows_defender','structural_only')")
    extend_check("ck_f12_integration_scope", "ck_file_validation_scope",
                 "kind IN ('windows_defender','structural_only') AND provider IS NULL "
                 "AND name IS NULL AND scope_kind IS NULL AND department_id IS NULL "
                 "AND secret_id IS NULL")
    extend_check("ck_f12_integration_config", "ck_file_validation_config",
                 "jsonb_typeof(config)='object' AND ((kind='windows_defender' "
                 "AND config ? 'timeout' AND config-'timeout'='{}'::jsonb "
                 "AND jsonb_typeof(config->'timeout')='number' "
                 "AND (config->>'timeout')~'^[0-9]+$' "
                 "AND (config->>'timeout')::numeric BETWEEN 1 AND 120) "
                 "OR (kind='structural_only' AND config='{}'::jsonb))")
    op.execute("""
        CREATE UNIQUE INDEX uq_active_file_validator ON integration_configs((true))
            WHERE is_active AND kind IN ('clamav','windows_defender','structural_only');
        CREATE UNIQUE INDEX uq_file_validator_kind ON integration_configs(kind)
            WHERE kind IN ('windows_defender','structural_only');
        DO $$ DECLARE identity text; BEGIN
            SELECT conname INTO STRICT identity FROM pg_constraint
                WHERE conrelid='public.private_assets'::regclass AND contype='c'
                AND pg_get_constraintdef(oid) LIKE '%scan_version%';
            EXECUTE format('ALTER TABLE private_assets DROP CONSTRAINT %I',identity);
        END $$;
        ALTER TABLE evidence_files DROP CONSTRAINT evidence_files_scan_engine_check;
        ALTER TABLE evidence_files ADD CONSTRAINT ck_evidence_validation_engine
            CHECK(scan_engine IN ('clamav','windows_defender','structural_only'));
    """)
    for table in ("private_assets", "evidence_files", "import_jobs"):
        op.execute(f"""
            ALTER TABLE {table} ADD CONSTRAINT ck_{table}_validation_provider CHECK(
                scan_version LIKE 'ClamAV %' OR scan_version LIKE 'WindowsDefender %'
                OR scan_version LIKE 'StructuralOnly %');
        """)


def downgrade():
    raise RuntimeError("Downgrade requires an approved fix-forward or isolated recovery plan")