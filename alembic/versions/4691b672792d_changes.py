"""changes

Revision ID: 4691b672792d
Revises: 67104714277b
Create Date: 2026-07-15 00:07:48.053856

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4691b672792d'
down_revision: Union[str, Sequence[str], None] = '67104714277b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
