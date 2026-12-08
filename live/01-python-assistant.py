from openai import OpenAI


# 1. Der Client liest den API-Key automatisch aus OPENAI_API_KEY.
client = OpenAI()

# 2. Diese Eingabe kommt in jedem Durchlauf neu von der Person am Terminal.
topic = input("Welchen Python-Begriff möchtest du besser verstehen? ").strip()

# 3. Der API-Aufruf verbindet feste Regeln mit der aktuellen Eingabe.
response = client.responses.create(
    model="gpt-6-luna",
    instructions=(
        "Du bist ein freundlicher Python-Assistent für Einsteiger:innen. "
        "Erkläre den Begriff in einfachen Worten, gib ein kurzes Beispiel "
        "und stelle am Ende eine Kontrollfrage."
    ),
    input=f"Der Begriff lautet: {topic}",
    max_output_tokens=300,
)

# 4. output_text ist wieder ein normaler Python-String.
answer = response.output_text

# 5. Ab hier arbeiten wir wie gewohnt mit dem Ergebnis weiter.
print("\nAntwort des Python-Assistenten:\n")
print(answer)
