import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from app.database import engine
from app.main import MAX_FILE_SIZE, app
from app.models import Benutzer, RolleEnum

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


@pytest.fixture
def testumgebung(monkeypatch, tmp_path):
    with engine.connect() as connection:
        transaktion = connection.begin()

        with Session(connection) as session:
            session.add(
                Benutzer(
                    name="Test",
                    email="test@example.com",
                    passwort_hash="kein-login",
                    rolle=RolleEnum.GRUPPENMITGLIED,
                )
            )
            session.commit()

        monkeypatch.setattr("app.main.engine", connection)
        monkeypatch.setattr("app.main.UPLOAD_ORDNER", tmp_path)
        monkeypatch.setattr("app.main.TEST_BENUTZER_EMAIL", "test@example.com")

        yield

        transaktion.rollback()


def test_upload_kassenbon_invalid_file_type():

    response = client.post(
        "/kassenbons", files={"file": ("test.txt", b"Test content", "text/plain")}
    )
    assert response.status_code == 415


def test_upload_kassenbon_file_too_large():
    large_content = b"a" * (
        MAX_FILE_SIZE + 1
    )  # Content larger than the maximum allowed size
    response = client.post(
        "/kassenbons", files={"file": ("test.jpg", large_content, "image/jpeg")}
    )
    assert response.status_code == 413


def test_upload_kassenbon_success(testumgebung):
    small_content = b"a" * 1024  # 1 KB
    response = client.post(
        "/kassenbons", files={"file": ("test.jpg", small_content, "image/jpeg")}
    )
    assert response.status_code == 201
    assert "id" in response.json()
