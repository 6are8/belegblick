# BelegBlick
Receipts extraction and analysis with LLMs (FastAPI, PostgreSQL)

[![CI](https://github.com/6are8/belegblick/actions/workflows/ci.yml/badge.svg)](https://github.com/6are8/belegblick/actions/workflows/ci.yml)

## Ziel
BelegBlick hilft Vereinsleitern, die Kassenbons ihrer Gruppen
automatisch auszuwerten, damit sie sofort nach dem Einkauf sehen,
wofür Geld ausgegeben wird, ohne jeden Bon Artikel für Artikel
lesen zu müssen.

## Nutzer & Problem
Ein Vereinsleiter betreut 4–5 Gruppen, die jede Woche einkaufen.
Heute liest er jeden Kassenbon selbst, Artikel für Artikel. Das
kostet ihn viel Zeit. Oder er bekommt die Statistik nur alle
1–2 Monate vom Steuerberater. Budgetüberschreitungen und
unnötige Käufe sieht er deshalb zu spät.

## Erfolgskriterien
1. Mindestens 97 % der Artikel (Name und Preis) werden korrekt
   erkannt, gemessen an 20 echten Kassenbons mit bekannter Lösung.
2. Die Ausgaben werden spätestens 30 Sekunden nach dem Hochladen
   in der Statistik angezeigt (statt nach 1–2 Monaten).


## Starten

Voraussetzungen: Python 3.13, Docker Desktop

1. Konfiguration anlegen:
   ```
   cp .env.example .env
   ```
2. Datenbank starten:
   ```
   docker compose up -d
   ```
3. Tabellen und Standard-Kategorien anlegen:
   ```
   alembic upgrade head
   ```
4. Testbenutzer anlegen (nur einmal, im aktiven venv):
   ```
   python -m scripts.testdaten
   ```   
5. API starten (im aktiven venv):
   ```
   fastapi dev app/main.py
   ```

Health-Check: http://localhost:8000/health