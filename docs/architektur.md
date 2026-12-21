# Architektur

> Diese Datei hat zwei Teile: die **Zielarchitektur** (Plan) und den **aktuellen Stand**. Der Stand wird nach jedem Milestone aktualisiert.

## 1. Zielarchitektur (geplant)

```mermaid
flowchart LR
    U[Vereinsleiter<br/>Browser] -->|Bon hochladen| A[FastAPI]
    M[Gruppenmitglied<br/>Browser] -->|Bon hochladen| A
    V -->|Bon hochladen| A
    A -->|Bild| L[LLM<br/>Bon auslesen]
    L -->|Artikel + Preise| A
    A <--> D[(PostgreSQL)]
    A -->|Statistik| U
```

**Datenfluss:**
1. Gruppenmitglied oder Leiter lädt ein Foto vom Kassenbon hoch
2. API schickt das Bild an das LLM
3. LLM gibt Artikel und Preise zurück
4. API prüft und speichert alles in PostgreSQL
5. Leiter sieht Statistik pro Gruppe und Kategorie

## 2. Aktueller Stand

### M0 – Setup ✅

```mermaid
flowchart LR
    B[Browser] -->|HTTP :8000| A[FastAPI<br/>lokal im venv]
    A -.->|noch nicht verbunden| D[(PostgreSQL<br/>Docker :5432)]
    G[GitHub Push / PR] --> C[CI: ruff + pytest]
```

- **FastAPI**: läuft lokal im venv, Endpoint `/health`
- **PostgreSQL**: in Docker, Daten im Volume `pgdata`
- **CI**: GitHub Actions prüft jeden Push

## 3. Entscheidungen
- Nur die Datenbank läuft in Docker. Die API läuft lokal, damit Änderungen sofort sichtbar sind.
- Passwörter in `.env`, nicht im Repo.