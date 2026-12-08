# AI-Lab – Antwortentwürfe für Workshop-Mails

Das Workshop-Team bekommt wiederkehrende Fragen per E-Mail. Ein Export liefert die Anfragen als JSON-Datei. Dein Skript erstellt zu jeder Mail einen Antwortentwurf und speichert ihn in einer eigenen Textdatei. Das Team prüft die Entwürfe und verschickt die Antworten selbst.

```text
E-Mail-Export → Python-Skript → ein API-Aufruf pro Mail → eine Textdatei pro Entwurf
```

## 1. JSON-Datei einlesen

### Eingabedaten untersuchen 
- Schau dir die `emails.json` Datei an, sie enthält die E-Mails die bei der Firma eingegangen sind
- Schau dir die Datenstruktur an (Tipp: Achte auf die Klammern).

### Daten in Python einlesen
Mit `requests` habt ihr JSON aus einer Web-Antwort mit `response.json()` in Python-Daten umgewandelt. Für eine lokale Datei öffnest du die Datei und übergibst sie an `json.load()`.

Dafür brauchst du folgende Schritte:
- Importiere `json` oben in [`starter.py`](./starter.py).
- Schau dir die bereits vorhandenen Pfade in der `starter.py` an und überlege was dort jeweils passiert
- Verwende diesen Block, um die JSON Datei einzulesen:

```python
with input_path.open(encoding="utf-8") as json_file:
    emails = json.load(json_file)
```

- Gib die Anzahl der Mails und in einer Schleife alle Betreffzeilen aus.



## 2. Einen Entwurf pro Mail erstellen

### Workshop-Infos und Anweisungen vorbereiten

Für den fiktiven Workshop gelten diese Informationen.

- Der Workshop findet am Samstag von 10 bis 12 Uhr online statt.
- Die Teilnahme ist kostenlos.
- Der Workshop ist für Menschen ohne Python-Vorkenntnisse gedacht.
- Ob es eine Aufzeichnung gibt, ist noch offen.

Formuliere die `instructions` in einer Variable. Sie geben dem Modell die gemeinsamen Vorgaben für alle Mails.
- Beachte dabei:
    - Formuliere die `instructions` mit den bekannten Workshop-Fakten.
    - Bitte das Modell um einen kurzen, freundlichen Antwortentwurf auf Deutsch.
    - Bei offenen Fragen soll der Entwurf deutlich machen, welche Auskunft das Team noch prüfen muss.
    - Ein Beispiel findest du unter [Instructions planen](../CHEATSHEET-DE.md#instructions-planen).

### Eine Anfrage pro Mail senden

Nun kannst du deine Anfrage an OpenAi schicken, dafür musst du:
- einmal den OpenAI-Client vor der Schleife erstellen
- In der Schleife aus Betreff und Nachrichtentext jeweils einen String für `input` bauen
- Rufe `gpt-6-luna` einmal pro Mail mit diesen `instructions` und dem aktuellen `input` auf.
- Ein Beispiel findest du unter [Eine Anfrage pro Datensatz](../CHEATSHEET-DE.md#eine-anfrage-pro-datensatz).

### Entwürfe sammeln

Sammle die Entwürfe wie die eingelesenen Mails als Liste von Dictionaries.

- Lege vor der Schleife eine leere Liste `entwuerfe` an.
- Erstelle nach jedem API-Aufruf ein Dictionary mit zwei Einträgen.
  - Unter `id` steht die ID der ursprünglichen Mail.
  - Unter `text` steht der Antworttext aus `response.output_text`.
- Füge jedes Dictionary mit `append()` zur Liste hinzu.

## 3. Entwürfe ablegen und prüfen

### Entwürfe speichern

Die ID wird zum Dateinamen, zum Beispiel `M-01.txt`.

- Schau im Starter nach, wohin `output_dir` zeigt.
- Lege den Ausgabeordner mit `output_dir.mkdir(exist_ok=True)` an.
- Durchlaufe nach den API-Aufrufen die Liste `entwuerfe` in einer zweiten Schleife.

Im folgenden Beispiel schreibt eine Schleife für jedes Rezept eine eigene Textdatei.

```python
from pathlib import Path

rezepte = [
    {"name": "tee", "notiz": "Fünf Minuten ziehen lassen."},
    {"name": "toast", "notiz": "Zwei Minuten toasten."},
]

ordner = Path("rezeptnotizen")
ordner.mkdir(exist_ok=True)

for rezept in rezepte:
    dateipfad = ordner / f"{rezept['name']}.txt"
    dateipfad.write_text(rezept["notiz"], encoding="utf-8")
```

- `rezept` steht in jedem Durchlauf für ein Dictionary aus der Liste `rezepte`.
- Der Name bestimmt den Dateinamen und die Notiz den Dateiinhalt.
- Übertrage das Muster auf deine Liste `entwuerfe`.

### Ergebnis prüfen

Starte das Skript im Ordner `python-ai-lab` im selben Terminal wie den Python-Assistenten.

```bash
python3 project/starter.py
```

- Öffne den Ordner `project/output/`.
- Prüfe, ob es für jede Mail genau eine Datei mit der passenden ID im Namen gibt.
- Vergleiche die Entwürfe mit den ursprünglichen Mails.
  - `M-01.txt` soll die kostenlose Teilnahme bestätigen.
  - `M-02.txt` soll erklären, dass der Workshop online stattfindet und sich an Einsteiger:innen richtet.
  - `M-03.txt` soll offenlassen, ob es eine Aufzeichnung geben wird.

### Weitere Mails ausprobieren

- Ergänze weitere fiktive Mails mit neuen IDs wie `M-04` in der JSON-Datei.
- Prüfe, ob für jede zusätzliche Mail eine eigene Datei entsteht.
