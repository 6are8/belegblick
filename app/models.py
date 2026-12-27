import enum
from datetime import date, datetime, time
from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class RolleEnum(enum.Enum):
    VEREINSLEITER = "vereinsleiter"
    GRUPPENMITGLIED = "gruppenmitglied"


class StatusEnum(enum.Enum):
    OFFEN = "offen"
    IN_BEARBEITUNG = "in_bearbeitung"
    ABGESCHLOSSEN = "abgeschlossen"
    FEHLGESCHLAGEN = "fehlgeschlagen"


class Base(DeclarativeBase):
    pass


class Kategorie(Base):
    __tablename__ = "kategorien"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True)


class Gruppe(Base):
    __tablename__ = "gruppen"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))


class Benutzer(Base):
    __tablename__ = "benutzer"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    passwort_hash: Mapped[str] = mapped_column(String(255))
    rolle: Mapped[RolleEnum]
    gruppe_id: Mapped[int | None] = mapped_column(ForeignKey("gruppen.id"))


class Kassenbon(Base):
    __tablename__ = "kassenbons"

    id: Mapped[int] = mapped_column(primary_key=True)
    haendler: Mapped[str | None] = mapped_column(String(255))
    datum: Mapped[date | None]
    uhrzeit: Mapped[time | None]
    summe: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    bild_pfad: Mapped[str] = mapped_column(String(255))
    status: Mapped[StatusEnum]
    gruppe_id: Mapped[int | None] = mapped_column(ForeignKey("gruppen.id"))
    hochgeladen_von: Mapped[int] = mapped_column(ForeignKey("benutzer.id"))
    erstellt_am: Mapped[datetime]


class Artikel(Base):
    __tablename__ = "artikel"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    kassenbon_id: Mapped[int] = mapped_column(ForeignKey("kassenbons.id"))
    kategorie_id: Mapped[int] = mapped_column(ForeignKey("kategorien.id"))
    preis: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    menge: Mapped[Decimal] = mapped_column(Numeric(10, 3))
