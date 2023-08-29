"""create new user_profile_photos

Revision ID: 304eed5e7866
Revises: 7f5fa06c4948
Create Date: 2023-08-08 14:54:51.028184

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '304eed5e7866'
down_revision = '7f5fa06c4948'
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
