"""create new user_profile_photos

Revision ID: 3f77267e6ae3
Revises: 3521b2227df5
Create Date: 2023-07-04 13:20:49.939342

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '3f77267e6ae3'
down_revision = '3521b2227df5'
branch_labels = None
depends_on = None


def upgrade() -> None:
    user_profile_photos = op.create_table(
        'user_profile_photos',
        sa.Column('photo_id', sa.Integer, primary_key=True),
        sa.Column('user_id', sa.Integer, nullable=True),
        sa.Column('photo', sa.Text, nullable=True),
        sa.Column('created_at', sa.DateTime, nullable=True),
        sa.Column('updated_at', sa.DateTime, nullable=True),
        sa.Column('deleted_at', sa.DateTime, nullable=True)
    )


def downgrade() -> None:
    op.drop_table('user_profile_photos')
