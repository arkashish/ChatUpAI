"""create index_chatup_threads_user_id table

Revision ID: 75366e341f31
Revises: f833880853f7
Create Date: 2026-12-08 06:11:23.434196

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '75366e341f31'
down_revision: Union[str, Sequence[str], None] = 'f833880853f7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
