from sqlalchemy.orm import Session

from app.database import engine
from app.models import Benutzer, Gruppe, RolleEnum

with Session(engine) as session:
    gruppe = Gruppe(name="Testgruppe")
    session.add(gruppe)
    session.flush()

    benutzer = Benutzer(
        name="Max Mustermann",
        email="max.mustermann@example.com",
        passwort_hash="hashed_password",
        rolle=RolleEnum.GRUPPENMITGLIED,
        gruppe_id=gruppe.id
    )
    session.add(benutzer)
    session.flush()

    session.commit()