from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from .database import engine

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "OK"}


@app.get("/health/db", status_code=200)
def health_db():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"status": "OK"}
    except OperationalError:
        raise HTTPException(
            status_code=503, detail={"status": "Error connecting to the database"}
        )
