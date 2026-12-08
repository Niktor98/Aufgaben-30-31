# OpenAI Python Cheat Sheet

## Schnell finden

- Beim Python-Assistenten helfen [Die wichtigsten Teile](#die-wichtigsten-teile) und [Häufige Probleme](#häufige-probleme).
- Für das Projekt findest du Beispiele unter [Instructions planen](#instructions-planen) und [Eine Anfrage pro Datensatz](#eine-anfrage-pro-datensatz).

## Das Grundmuster

```python
from openai import OpenAI


client = OpenAI()

response = client.responses.create(
    model="gpt-6-luna",
    instructions="Antworte kurz und in einfacher Sprache.",
    input="Erkläre mir Python-Dictionaries.",
    max_output_tokens=200,
)

print(response.output_text)
```

```text
Python-Eingabe -> Responses API -> Modell -> response.output_text
```

## Vorbereitung

- Führe die Befehle im Ordner `python-ai-lab` aus und ersetze `dein-key` durch den Kurs-Key.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
export OPENAI_API_KEY="dein-key"
```

Das Modul liest den Key automatisch. Schreibe ihn niemals in den Python-Code.

Nach der Arbeit:

```bash
unset OPENAI_API_KEY
```

## Die wichtigsten Teile

| Teil | Bedeutung |
| --- | --- |
| `OpenAI()` | erzeugt den API-Client |
| `client.responses.create()` | sendet die Anfrage an die API und gibt das Antwortobjekt zurück |
| `model` | wählt das Modell |
| `instructions` | feste Rolle, Regeln und Ausgabeform |
| `input` | aktuelle Frage oder Daten |
| `max_output_tokens` | begrenzt die Antwortlänge |
| `response.output_text` | erzeugter Text als Python-String |

- Python-`input()` liest Text am Terminal ein.
- Der Parameter `input` in `client.responses.create()` übergibt den Text an das Modell.

## Instructions planen

```python
instructions = """
Du bist ein Feedback-Coach für Projektideen.
Prüfe Verständlichkeit und Umsetzbarkeit.
Nenne zuerst eine Stärke und danach zwei konkrete Verbesserungen.
Antworte auf Deutsch und bleibe unter 120 Wörtern.
""".strip()
```

Hilfreiche Fragen:

- Welche Rolle hat das Modell?
- Welche Aufgabe soll es erledigen?
- Welche Regeln oder Kriterien gelten?
- Wie soll die Antwort aussehen?

Für die folgenden API-Beispiele verwendest du den `client` aus dem Grundmuster und die Variable `instructions` aus diesem Abschnitt. Den Text in `instructions` passt du an die jeweilige Aufgabe an.

## Benutzereingabe senden

```python
user_text = input("Deine Frage: ").strip()

response = client.responses.create(
    model="gpt-6-luna",
    instructions=instructions,
    input=user_text,
    max_output_tokens=300,
)

print(response.output_text)
```

## Eine Anfrage pro Datensatz

- Wenn du für jeden Eintrag eine eigene Antwort brauchst, rufe die API in der Schleife einmal pro Eintrag auf.
- Den Client aus dem Grundmuster erstellst du einmal.
- Die Anweisung bleibt gleich.
- Der Text in `input` ändert sich mit jedem Durchlauf.

```python
instructions = "Fasse den Text in einem Satz zusammen."
texts = [
    "Die Stadtbibliothek hat ab Mai auch am Samstag geöffnet.",
    "Beim Fahrradkurs lernen Kinder, wie sie sicher abbiegen.",
]

for text in texts:
    response = client.responses.create(
        model="gpt-6-luna",
        instructions=instructions,
        input=text,
        max_output_tokens=300,
    )
    print(response.output_text)
```

- OpenAI kann bei mehreren Anfragen denselben Promptanfang wiederverwenden.
- Bei GPT-6 Luna muss dieser identische Anfang mindestens 1.024 Tokens lang sein. [Prompt Caching bei OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching)
- Die kurzen Vorgaben im Projekt liegen voraussichtlich darunter.

## Mehrere JSON-Einträge gemeinsam senden (wird nicht im Projekt verwendet)

```python
import json
from pathlib import Path


data_path = Path(__file__).parent / "data" / "ideas.json"

with data_path.open(encoding="utf-8") as json_file:
    ideas = json.load(json_file)

ideas_text = ""

for idea in ideas:
    ideas_text += f"Titel: {idea['title']}\n"
    ideas_text += f"Beschreibung: {idea['description']}\n\n"

response = client.responses.create(
    model="gpt-6-luna",
    instructions=instructions,
    input=ideas_text,
    max_output_tokens=600,
)
```

Das Modell erhält Text. Die Schleife überführt die bekannte Liste aus
Dictionaries deshalb zuerst in einen gemeinsamen String. Prüfe diesen String
mit `print()`, bevor du die API aufrufst.

## Textdateien aus einem Ordner lesen (optional)

```python
from pathlib import Path


text_folder = Path(__file__).parent / "texts"
text_files = list(text_folder.glob("*.txt"))[:5]
documents_text = ""

for file_path in text_files:
    text = file_path.read_text(encoding="utf-8")
    documents_text += f"Datei: {file_path.name}\n{text}\n\n"
```

- `glob("*.txt")` findet nur Textdateien
- `[:5]` begrenzt die Anzahl
- lies nur kurze, nicht vertrauliche Dateien ein
- prüfe `documents_text` und sende alle Texte gemeinsam in einem API-Aufruf

## Zwei Gesprächsschritte verbinden

```python
first_response = client.responses.create(
    model="gpt-6-luna",
    instructions=instructions,
    input="Was ist eine Python-Liste?",
    max_output_tokens=200,
)

second_response = client.responses.create(
    model="gpt-6-luna",
    instructions=instructions,
    previous_response_id=first_response.id,
    input="Gib mir dazu ein Beispiel.",
    max_output_tokens=200,
)

print(second_response.output_text)
```

`previous_response_id` verbindet die neue Anfrage mit der vorherigen Antwort.
Die `instructions` werden bei der neuen Anfrage erneut angegeben.

## Kosten klein halten

- verwende kurze Testeingaben
- begrenze Antworten mit `max_output_tokens`
- teste Schleifen zuerst ohne API-Aufruf
- beende Chat-Schleifen mit einem klaren Wort wie `ende`
- fasse Datensätze in einem Aufruf zusammen, wenn du eine gemeinsame Auswertung brauchst

## Häufige Probleme

- fehlender Key: Ist `OPENAI_API_KEY` im aktuellen Terminal gesetzt?
- `AuthenticationError`: Key prüfen und bei Verdacht sofort ersetzen
- `RateLimitError`: kurz warten oder Projektlimit prüfen
- `APIConnectionError`: Internetverbindung prüfen
- leere oder abgeschnittene Antwort: Eingabe und `max_output_tokens` prüfen
- unpassende Antwort: Instructions konkreter formulieren und erneut testen

## Sicher arbeiten

- keine API-Keys committen, teilen oder in Screenshots zeigen
- keine privaten, vertraulichen oder sensiblen Daten senden
- Antworten können falsch sein und brauchen menschliche Prüfung
- keine wichtigen Entscheidungen über Menschen automatisieren

Weiterlesen:

- [OpenAI Python Quickstart](https://developers.openai.com/api/docs/quickstart)
- [Text generation](https://developers.openai.com/api/docs/guides/text)
- [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
