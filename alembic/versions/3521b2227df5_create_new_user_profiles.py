"""create new user_profiles

Revision ID: 3521b2227df5
Revises: c4fe7833264f
Create Date: 2023-07-04 09:03:43.276193

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '3521b2227df5'
down_revision = 'c4fe7833264f'
branch_labels = None
depends_on = None


def upgrade() -> None:
    user_profiles = op.create_table(
        'user_profiles',
        sa.Column('profile_id', sa.Integer, primary_key=True),
        sa.Column('user_id', sa.Integer, nullable=True),
        sa.Column('photo', sa.Text, nullable=True),
        sa.Column('address', sa.Text, nullable=True),
        sa.Column('phone_number', sa.Integer, nullable=True),
        sa.Column('gender', sa.String(255), nullable=True),
        sa.Column('created_at', sa.Date()),
        sa.Column('updated_at', sa.Date()),
        sa.Column('deleted_at', sa.Date())
    )


def downgrade() -> None:
    op.drop_table('user_profiles')
