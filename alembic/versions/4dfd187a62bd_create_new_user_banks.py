"""create new user_banks

Revision ID: 4dfd187a62bd
Revises: 304eed5e7866
Create Date: 2023-08-08 14:55:53.093541

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '4dfd187a62bd'
down_revision = '304eed5e7866'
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
