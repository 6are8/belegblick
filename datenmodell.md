# Datenmodell (MVP)

## Diagramm

```mermaid
erDiagram
    GRUPPE |o--o{ BENUTZER : hat
    GRUPPE ||--o{ KASSENBON : hat
    BENUTZER ||--o{ KASSENBON : laedt_hoch
    KASSENBON ||--|{ ARTIKEL : enthaelt
    KATEGORIE ||--o{ ARTIKEL : ordnet_zu

    BENUTZER {
        int id PK
        string name
        string email
        string passwort_hash
        string rolle
        int gruppe_id FK
    }
    GRUPPE {
        int id PK
        string name
    }
    KASSENBON {
        int id PK
        string haendler
        date datum
        decimal summe
        string bild_pfad
        string status
        int gruppe_id FK
        int hochgeladen_von FK
        datetime erstellt_am
    }
    ARTIKEL {
        int id PK
        string name
        int menge
        decimal preis
        int kassenbon_id FK
        int kategorie_id FK
    }
    KATEGORIE {
        int id PK
        string name
    }
```

## Beziehungen
- Gruppe 1:n Benutzer (der Vereinsleiter hat keine Gruppe)
- Gruppe 1:n Kassenbon
- Benutzer 1:n Kassenbon (hochgeladen_von)
- Kassenbon 1:n Artikel (mindestens ein Artikel)
- Kategorie 1:n Artikel

## Entscheidungen
- Kategorie als Tabelle statt Enum: später vom Leiter verwaltbar (US-7).
- Seed-Daten: Lebensmittel, Getränke, Hygiene, Unkategorisiert.
- Wird eine Kategorie gelöscht, wandern ihre Artikel nach „Unkategorisiert“.
- Geldbeträge als Decimal statt Float: keine Rundungsfehler.
- Nur Passwort-Hash, nie das Passwort selbst.
- Kein Geburtsdatum: Datenminimierung (DSGVO).
- Budget erst später (US-4).