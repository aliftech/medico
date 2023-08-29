"""create new users

Revision ID: 403920b008d6
Revises: ee9e650ae0f7
Create Date: 2023-08-08 14:59:42.758456

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '403920b008d6'
down_revision = 'ee9e650ae0f7'
branch_labels = None
depends_on = None


def upgrade() -> None:
    user = op.create_table(
        'users',
        sa.Column('user_id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('email', sa.String(255)),
        sa.Column('password', sa.String(255)),
        sa.Column('status', sa.Enum('active', 'inactive', name='user_status')),
        sa.Column('created_at', sa.DateTime()),
        sa.Column('updated_at', sa.DateTime()),
        sa.Column('deleted_at', sa.DateTime())
    )


def downgrade() -> None:
    op.drop_table('users')
