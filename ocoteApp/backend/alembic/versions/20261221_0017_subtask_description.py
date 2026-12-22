import sqlalchemy as sa

from alembic import op

revision = "20261221_0017"
down_revision = "20261221_0016"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("subtasks", sa.Column("description", sa.Text(), nullable=False,
                                        server_default=sa.text("''")))
    op.create_check_constraint("ck_subtasks_description_length", "subtasks",
                               "length(description) <= 10000")


def downgrade():
    raise RuntimeError("Subtask description requires approved fix-forward or isolated recovery")