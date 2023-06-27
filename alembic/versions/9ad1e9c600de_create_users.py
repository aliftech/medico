"""create users

Revision ID: 9ad1e9c600de
Revises: 
Create Date: 2023-06-27 10:25:30.509833

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '9ad1e9c600de'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        'users',
        sa.Column('user_id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('email', sa.String(255)),
        sa.Column('password', sa.String(255)),
        sa.Column('status', sa.Enum('active', 'inactive', name='user_status')),
        sa.Column('created_at', sa.Date()),
        sa.Column('updated_at', sa.Date()),
        sa.Column('deleted_at', sa.Date())
    )


def downgrade() -> None:
    op.drop_table('users')
