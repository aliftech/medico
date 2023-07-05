"""create new users

Revision ID: cc3b02454c44
Revises: 
Create Date: 2023-07-04 08:35:29.704998

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'cc3b02454c44'
down_revision = None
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
