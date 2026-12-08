from openai import OpenAI
import json
from pathlib import Path


project_dir = Path(__file__).parent
input_path = project_dir / "data" / "emails.json"
output_dir = project_dir / "output"

with input_path.open(encoding="utf-8") as json_file:
    emails = json.load(json_file)

print(f"Anzahl der E-Mails: {len(emails)}")

for email in emails:
    print(email["subject"])

instructions = (
    "Du bist ein freundlicher Assistent des Workshop-Teams. "
    "Der Python-Workshop findet am Samstag von 10 bis 12 Uhr online statt. "
    "Die Teilnahme ist kostenlos. "
    "Der Workshop ist für Menschen ohne Python-Vorkenntnisse gedacht. "
    "Ob es eine Aufzeichnung gibt, ist noch offen. "
    "Schreibe einen kurzen und freundlichen Antwortentwurf auf Deutsch. "
    "Bei offenen Fragen soll deutlich werden, welche Auskunft das Team noch prüfen muss."
)
client = OpenAI()

entwuerfe = []

for email in emails:
    user_input = f"Betreff: {email['subject']}\nNachricht: {email['body']}"

    response = client.responses.create(
        model="gpt-6-luna",
        instructions=instructions,
        input=user_input,
        max_output_tokens=300,
    )

    entwuerfe.append({
        "id": email["id"],
        "text": response.output_text
    })

output_dir.mkdir(exist_ok=True)

for entwurf in entwuerfe:
    file_path = output_dir / f"{entwurf['id']}.txt"
    file_path.write_text(entwurf["text"], encoding="utf-8")
