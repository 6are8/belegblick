from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.database import engine
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "OK"}


def test_health_db():
    response = client.get("/health/db")
    assert response.status_code == 200
    assert response.json() == {"status": "OK"}


def test_health_db_failure(monkeypatch):
    def fake_connect():
        raise OperationalError("SELECT 1", {}, Exception("DB aus"))

    monkeypatch.setattr(engine, "connect", fake_connect)

    response = client.get("/health/db")

    assert response.status_code == 503
    assert response.json() == {"detail": {"status": "Error connecting to the database"}}
