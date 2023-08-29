"""create new meat_storage_guidelines

Revision ID: 5a99f82e991d
Revises: 9dee76eb6ff1
Create Date: 2023-08-08 15:08:05.970204

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '5a99f82e991d'
down_revision = '9dee76eb6ff1'
branch_labels = None
depends_on = None


def upgrade() -> None:
    meat_storage_guidelines = op.create_table(
        "meat_storage_guidelines",
        sa.Column("guide_id", sa.Integer, primary_key=True),
        sa.Column("process_type", sa.String(255), nullable=True),
        sa.Column("meat_type", sa.String(255), nullable=True),
        sa.Column("animal_type", sa.String(255), nullable=True),
        sa.Column("temperature", sa.String(255), nullable=True),
        sa.Column("storage_time", sa.String(255), nullable=True),
        sa.Column("created_at", sa.DateTime()),
        sa.Column("updated_at", sa.DateTime()),
        sa.Column("deleted_at", sa.DateTime())
    )


def downgrade() -> None:
    op.drop_table("meat_storage_guidelines")
