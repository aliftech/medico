"""create new user_banks

Revision ID: 44b328bc5a43
Revises: 3f77267e6ae3
Create Date: 2023-07-05 10:23:39.275501

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '44b328bc5a43'
down_revision = '3f77267e6ae3'
branch_labels = None
depends_on = None


def upgrade() -> None:
    user_banks = op.create_table(
        "user_banks",
        sa.Column("bank_id", sa.Integer, primary_key=True),
        sa.Column("user_id", sa.Integer, nullable=True),
        sa.Column("bank_code", sa.Integer, nullable=True),
        sa.Column("account_number", sa.Integer, nullable=True),
        sa.Column("account_name", sa.String(255), nullable=True),
        sa.Column("bank_street", sa.Text, nullable=True),
        sa.Column("created_at", sa.DateTime()),
        sa.Column("updated_at", sa.DateTime()),
        sa.Column("deleted_at", sa.DateTime())
    )


def downgrade() -> None:
    op.drop_column("user_banks")
