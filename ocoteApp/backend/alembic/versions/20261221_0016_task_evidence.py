import sqlalchemy as sa

from alembic import op

revision = "20261221_0016"
down_revision = "20261221_0015"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "tasks",
        sa.Column("requires_evidence", sa.Boolean(), nullable=False, server_default=sa.false()),
    )


def downgrade():
    raise RuntimeError("Task evidence requires approved fix-forward or isolated recovery")