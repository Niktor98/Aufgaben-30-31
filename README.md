# AI-Lab – Text mit Python und der OpenAI API verarbeiten

- Probiere das Python-Paket `openai` mit dem [Python-Assistenten](./live/01-python-assistant.py) aus. Wenn du seinen Ablauf erklären kannst, fängst du mit dem eigenen Projekt an.
- Das [OpenAI-Cheat-Sheet](./CHEATSHEET-DE.md) kannst du jederzeit zum Nachschlagen nutzen.

## OpenAI API und Python-SDK

- Die **OpenAI API** ist eine Schnittstelle, über die dein Programm ein KI-Modell bei OpenAI nutzen kann. Dein Programm sendet eine Anfrage über das Internet. Das Modell verarbeitet die Eingabe bei OpenAI und die API liefert die Antwort zurück.
- Das **Python-SDK** ist das Paket `openai`, das du für dieses Lab installierst. SDK steht für *Software Development Kit*. Das Paket stellt Python-Methoden bereit, die deine Anfrage an die API schicken und die Antwort als Python-Objekt verfügbar machen.
- Dein Programm kann so Texte zusammenfassen, Begriffe erklären oder Feedback zu Projektideen geben. Der Python-Assistent erklärt einen Begriff, den du am Terminal eingibst.

Ein Beispiel für einen API-Aufruf mit Python findest du im [OpenAI-Quickstart](https://developers.openai.com/api/docs/quickstart).

## 1. Python-Assistenten ausprobieren

- Öffne ein Terminal im Ordner `python-ai-lab`.
- Richte die virtuelle Umgebung ein und installiere das Paket.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

- Ersetze `dein-key` durch den Kurs-Key. Halte den Key aus dem Code und aus Git heraus.
- Starte den Python-Assistenten und gib einen Python-Begriff ein, zum Beispiel `Dictionary`. Der API-Aufruf braucht Internet und verbraucht Guthaben.

```bash
export OPENAI_API_KEY="dein-key"
python3 live/01-python-assistant.py
```

- Falls der Start scheitert, schau unter [Häufige Probleme](./CHEATSHEET-DE.md#häufige-probleme) nach.

## 2. Den Ablauf im Code nachvollziehen

- Öffne [das Skript des Python-Assistenten](./live/01-python-assistant.py) und verfolge deine Eingabe bis zur Ausgabe.
- `OpenAI()` erstellt den Client und liest den API-Key aus `OPENAI_API_KEY`. `input()` liest deinen Begriff am Terminal ein.
- `client.responses.create()` sendet die Anfrage. `instructions` gibt vor, wie der Python-Assistent antworten soll. Der Parameter `input` enthält den Text mit deinem Begriff.
- `response.output_text` liefert den Antworttext als Python-String. `print()` zeigt ihn im Terminal an.
- Die übrigen Parameter findest du unter [Die wichtigsten Teile](./CHEATSHEET-DE.md#die-wichtigsten-teile).
- Ein weiteres Python-Beispiel für `instructions` und `input` findest du im [OpenAI-Leitfaden zur Textgenerierung](https://developers.openai.com/api/docs/guides/text#message-roles-and-instruction-following).

**Beantworte diese drei Fragen am Code.**

- Wo liest das Skript deinen Begriff ein?
- Welche Informationen stehen in `instructions` und welche gehen als `input` an das Modell?
- Wie kommt der erzeugte Text aus der API-Antwort ins Terminal?

## 3. Mit dem Projekt anfangen

- Sobald du die drei Fragen beantworten kannst, öffne die [Projektaufgabe](./project/task-de.md). Du erstellst Antwortentwürfe für Workshop-Mails. Arbeite im selben Terminal aus dem Ordner `python-ai-lab` weiter.
- Wenn du beim Projekt Hilfe brauchst, schau unter [Instructions planen](./CHEATSHEET-DE.md#instructions-planen) oder [Eine Anfrage pro Datensatz](./CHEATSHEET-DE.md#eine-anfrage-pro-datensatz) nach.
