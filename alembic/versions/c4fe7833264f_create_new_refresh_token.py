"""create new refresh_token

Revision ID: c4fe7833264f
Revises: cc3b02454c44
Create Date: 2023-07-04 08:36:45.359196

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'c4fe7833264f'
down_revision = 'cc3b02454c44'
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
