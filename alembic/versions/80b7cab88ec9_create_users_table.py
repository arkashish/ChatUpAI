"""Create users table

Revision ID: 80b7cab88ec9
Revises: 
Create Date: 2026-12-05 21:18:38.291412

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '80b7cab88ec9'
down_revision: Union[str, Sequence[str], None] = 'f833880853f7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # op.create_table(
    #     "chatup_users",
    #     sa.Column("user_id", sa.Text(), primary_key=True),
    #     sa.Column("display_name", sa.Text(), nullable=False),
    #     sa.Column(
    #         "created_at",
    #         sa.DateTime(timezone=True),
    #         server_default=sa.text("now()"),
    #         nullable=False,
    #     ),
    # )
    op.create_index(
        "ix_chatup_threads_user_id",
        "chatup_threads",
        ["user_id"],
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index("ix_chatup_threads_user_id", table_name="chatup_threads")
