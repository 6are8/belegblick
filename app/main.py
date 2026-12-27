from fastapi import FastAPI, File, HTTPException, UploadFile
from sqlalchemy import text
from sqlalchemy.exc import OperationalError


from .database import engine

app = FastAPI()

ALLOWED_TYPES = ["image/jpeg", "image/png", "application/pdf"]
MAX_FILE_SIZE = 10 * 1024 * 1024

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


@app.post("/kassenbons")
async def upload_kassenbon(file: UploadFile):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=415, detail="Nur JPG, PNG oder PDF erlaubt")
    if file.size > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="Datei zu groß (max. 10 MB)")
    return {"filename": file.filename, "content_type": file.content_type}
