"""create new bank_masters

Revision ID: 7497c0c8a203
Revises: 44b328bc5a43
Create Date: 2023-07-06 10:23:45.735645

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '7497c0c8a203'
down_revision = '44b328bc5a43'
branch_labels = None
depends_on = None


def upgrade() -> None:
    bank_masters = op.create_table(
        "bank_masters",
        sa.Column("id_bank ", sa.Integer, primary_key=True),
        sa.Column("bank_code", sa.String(255), nullable=True),
        sa.Column("bank_name", sa.String(255), nullable=True),
        sa.Column("bank_street", sa.Text, nullable=True),
        sa.Column("phone", sa.String(255), nullable=True),
        sa.Column("fax", sa.String(255), nullable=True),
        sa.Column("website", sa.String(255), nullable=True),
        sa.Column("created_at", sa.DateTime()),
        sa.Column("updated_at", sa.DateTime()),
        sa.Column("deleted_at", sa.DateTime())
    )


def downgrade() -> None:
    op.drop_table("bank_masters")
