from datetime import date, time
from decimal import Decimal

from pydantic import BaseModel


class ArtikelErgebnis(BaseModel):
    name: str
    menge: Decimal
    preis: Decimal


class BonErgebnis(BaseModel):
    haendler: str | None
    datum: date | None
    uhrzeit: time | None
    summe: Decimal | None
    artikel: list[ArtikelErgebnis]
