"""changes

Revision ID: 6709747b6016
Revises: 6be2c8f5a45d
Create Date: 2026-07-15 00:48:19.512268

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6709747b6016'
down_revision: Union[str, Sequence[str], None] = '6be2c8f5a45d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
