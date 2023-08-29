"""create new refresh_token

Revision ID: ee9e650ae0f7
Revises: 471500030852
Create Date: 2023-08-08 14:58:42.789307

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'ee9e650ae0f7'
down_revision = '471500030852'
branch_labels = None
depends_on = None


def upgrade() -> None:
    refresh_token = op.create_table(
        'refresh_token',
        sa.Column('token_id', sa.Integer, primary_key=True),
        sa.Column('user_id', sa.Integer, nullable=True),
        sa.Column('token', sa.Text, nullable=True),
        sa.Column('expired_at', sa.DateTime()),
        sa.Column('created_at', sa.DateTime()),
        sa.Column('updated_at', sa.DateTime()),
        sa.Column('deleted_at', sa.DateTime())
    )


def downgrade() -> None:
    op.drop_table('refresh_token')
