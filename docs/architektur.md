# Architektur

> Diese Datei hat zwei Teile: die **Zielarchitektur** (Plan) und den **aktuellen Stand**. Der Stand wird nach jedem Milestone aktualisiert.

## 1. Zielarchitektur (geplant)

```mermaid
flowchart LR
    M[Gruppenmitglied<br/>Browser] -->|Bon hochladen| A[FastAPI]
    V[Vereinsleiter<br/>Browser] -->|Bon hochladen + Korrektur| A
    A -->|Bild| L[LLM<br/>Bon auslesen]
    L -->|Artikel + Preise| A
    A <--> D[(PostgreSQL)]
    A -->|Hinweis + Statistik| V
```

**Datenfluss:**
1. Gruppenmitglied oder Leiter lädt ein Foto vom Kassenbon hoch
2. API schickt das Bild an das LLM
3. LLM gibt Artikel, Preise und Gesamtsumme zurück
4. API vergleicht die Summe der Artikel mit der Bon-Summe und speichert den Bon
5. Bei Abweichung erscheint ein Hinweis, der Leiter korrigiert die Artikel
6. Leiter sieht die Statistik pro Gruppe und Kategorie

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