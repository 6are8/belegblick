 

# Anforderungen

## Rollen
- **Vereinsleiter:** sieht alle Gruppen, legt Budgets und Regeln fest.
- **Gruppenmitglied:** lädt Kassenbons seiner Gruppe hoch.

## User Stories

### US-1 Kassenbon hochladen
Als Gruppenmitglied oder Vereinsleiter möchte ich einen Kassenbon
fotografieren und hochladen, damit alle Bons an einem Ort sind.
- [ ] Der Leiter wählt beim Hochladen die Gruppe aus.
- [ ] Upload von JPG, PNG oder PDF (max. 10 MB) ist möglich.
- [ ] Die KI erkennt Händler, Datum, Artikel (Name, Preis) und Gesamtsumme.
- [ ] Bei unlesbarem Bild oder falschem Dateityp erscheint eine Fehlermeldung.
- [ ] Der Bon ist für die eigene Gruppe und den Leiter sichtbar, nicht für andere Gruppen.

### US-2 Erkannte Daten korrigieren
Als Vereinsleiter möchte ich die erkannten Artikel eines Bons
korrigieren können, damit Fehler der KI die Statistik nicht verfälschen.
- [ ] Artikel können bearbeitet, hinzugefügt und gelöscht werden.
- [ ] Die Summe wird nach jeder Änderung neu berechnet.
- [ ] Weicht die Summe der Artikel von der Bon-Summe ab, wird ein Hinweis angezeigt.

### US-3 Ausgaben nach Kategorien
Als Vereinsleiter möchte ich die Ausgaben nach Kategorien sehen,
damit ich weiß, wofür das Geld ausgegeben wird.
- [ ] Jeder Artikel wird automatisch einer Kategorie zugeordnet.
- [ ] Der Leiter kann die Kategorie eines Artikels ändern.
- [ ] Ausgaben pro Kategorie sind nach Gruppe und Zeitraum filterbar.

### US-4 Budget pro Gruppe
Als Vereinsleiter möchte ich für jede Gruppe ein monatliches Budget
festlegen, damit ich sofort sehe, wenn eine Gruppe es überschreitet.
- [ ] Budget pro Gruppe und Monat ist einstellbar.
- [ ] Verbrauch wird in Euro und Prozent angezeigt.
- [ ] Ab 100 % wird die Gruppe rot markiert.

### US-5 Erlaubte Kategorien
Als Vereinsleiter möchte ich pro Gruppe festlegen, welche Kategorien
erlaubt sind, damit unerlaubte Käufe erkannt werden.
- [ ] Erlaubte Kategorien sind pro Gruppe auswählbar.
- [ ] Unerlaubte Artikel werden im Bon markiert.

### US-6 Benachrichtigung (später)
Als Vereinsleiter möchte ich benachrichtigt werden, wenn eine Gruppe
etwas Unerlaubtes kauft, damit ich schnell reagieren kann.
- [ ] Der Leiter bekommt eine E-Mail mit Gruppe, Bon und Artikel.


## MVP-Abgrenzung
**MVP:** US-1, US-2, US-3
**Später:** US-4, US-5, US-6

Begründung: Der Leiter kennt die Budgets selbst. Wichtig ist,
dass er die Gesamtausgaben pro Gruppe sofort sieht.