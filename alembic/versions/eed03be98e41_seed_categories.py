"""seed categories

Revision ID: eed03be98e41
Revises: 6701009f2685
Create Date: 2026-12-27 04:22:34.075608

"""

from typing import Sequence, Union

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "eed03be98e41"
down_revision: Union[str, Sequence[str], None] = "6701009f2685"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

kategorien = sa.table("kategorien", sa.column("name", sa.String))

KATEGORIEN = [
    "Lebensmittel",
    "Getränke",
    "Süßigkeiten & Snacks",
    "Haushalt & Reinigung",
    "Hygiene & Pflege",
    "Büro & Bastelbedarf",
    "Elektronik & Zubehör",
    "Kleidung & Accessoires",
    "Sport & Freizeit",
    "Geschenke & Dekoration",
    "Sonstiges",
    "Unkategorisiert",
]


def upgrade() -> None:
    op.bulk_insert(kategorien, [{"name": name} for name in KATEGORIEN])


def downgrade() -> None:
    op.execute(kategorien.delete().where(kategorien.c.name.in_(KATEGORIEN)))
