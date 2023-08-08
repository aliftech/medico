"""create table meat_assesment_images

Revision ID: cceab541b0d9
Revises: 98a509863bfb
Create Date: 2023-08-08 14:18:24.738056

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'cceab541b0d9'
down_revision = '98a509863bfb'
branch_labels = None
depends_on = None


def upgrade() -> None:
    meat_assesment_images = op.create_table(
        'meat_assesment_images',
        sa.Column('image_id', sa.Integer, primary_key=True),
        sa.Column('image_class', sa.String(255), nullable=True),
        sa.Column('image', sa.Text, nullable=True),
        sa.Column('created_by', sa.String(255), nullable=True),
        sa.Column('created_at', sa.DateTime()),
        sa.Column('updated_at', sa.DateTime()),
        sa.Column('deleted_at', sa.DateTime()),
    )


def downgrade() -> None:
    op.drop_table('meat_assesment_images')
