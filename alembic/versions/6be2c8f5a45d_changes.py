"""changes

Revision ID: 6be2c8f5a45d
Revises: 4691b672792d
Create Date: 2026-07-15 00:47:47.773702

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6be2c8f5a45d'
down_revision: Union[str, Sequence[str], None] = '4691b672792d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
