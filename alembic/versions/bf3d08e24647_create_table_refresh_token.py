"""create table refresh_token

Revision ID: bf3d08e24647
Revises: 5c8a8a8b8b48
Create Date: 2023-07-02 11:47:00.190106

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'bf3d08e24647'
down_revision = '5c8a8a8b8b48'
branch_labels = None
depends_on = None


def upgrade() -> None:
    refresh_token = op.create_table(
        'refresh_token',
        sa.Column('token_id', sa.Integer, primary_key=True),
        sa.Column('user_id', sa.Integer, nullable=True),
        sa.Column('token', sa.Text, nullable=True),
        sa.Column('expired_at', sa.Date()),
        sa.Column('created_at', sa.Date()),
        sa.Column('updated_at', sa.Date()),
        sa.Column('deleted_at', sa.Date())
    )


def downgrade() -> None:
    op.drop_table('refresh_token')
