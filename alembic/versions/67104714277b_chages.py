"""chages

Revision ID: 67104714277b
Revises: 345f163c9aef
Create Date: 2026-07-15 00:07:38.425638

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '67104714277b'
down_revision: Union[str, Sequence[str], None] = '345f163c9aef'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
