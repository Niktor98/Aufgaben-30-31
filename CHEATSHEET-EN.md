# OpenAI Python Cheat Sheet

## The basic pattern

```python
from openai import OpenAI


client = OpenAI()

response = client.responses.create(
    model="gpt-6-luna",
    instructions="Reply briefly and use simple language.",
    input="Explain Python dictionaries to me.",
    max_output_tokens=200,
)

print(response.output_text)
```

```text
Python input -> Responses API -> model -> response.output_text
```

## Setup

```bash
python3 -m pip install openai
export OPENAI_API_KEY="your-key"
```

The module reads the key automatically. Never write it in Python code.

After working:

```bash
unset OPENAI_API_KEY
```

## Important parts

| Part | Meaning |
| --- | --- |
| `OpenAI()` | creates the API client |
| `model` | selects the model |
| `instructions` | fixed role, rules, and response format |
| `input` | current question or data |
| `max_output_tokens` | limits the possible response length |
| `response.output_text` | generated text as a Python string |

## Plan instructions

```python
instructions = """
You are a feedback coach for project ideas.
Review clarity and feasibility.
First name one strength and then two concrete improvements.
Use plain English and stay below 120 words.
""".strip()
```

Useful questions:

- What role does the model have?
- What task should it complete?
- Which rules or criteria apply?
- What should the response look like?

## Send user input

```python
user_text = input("Your question: ").strip()

response = client.responses.create(
    model="gpt-6-luna",
    instructions=instructions,
    input=user_text,
    max_output_tokens=300,
)

print(response.output_text)
```

## One request per record

- If you need a separate response for every record, call the API once per record inside the loop.
- Create the client from the basic pattern once.
- Keep the instructions the same.
- Change the `input` text on each pass through the loop.

```python
instructions = "Summarize the text in one sentence."
texts = [
    "The city library will also open on Saturdays starting in May.",
    "The cycling course teaches children how to turn safely.",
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

- OpenAI can reuse the same opening portion of a prompt across requests.
- GPT-6 Luna requires at least 1,024 matching tokens at the start. [OpenAI prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- The short project instructions are likely below that threshold.

## Send several JSON records together

```python
import json
from pathlib import Path


data_path = Path(__file__).parent / "data" / "ideas.json"

with data_path.open(encoding="utf-8") as json_file:
    ideas = json.load(json_file)

ideas_text = ""

for idea in ideas:
    ideas_text += f"Title: {idea['title']}\n"
    ideas_text += f"Description: {idea['description']}\n\n"

response = client.responses.create(
    model="gpt-6-luna",
    instructions=instructions,
    input=ideas_text,
    max_output_tokens=600,
)
```

The model receives text. The loop therefore turns the familiar list of
dictionaries into one shared string. Check that string with `print()` before
calling the API.

## Read text files from a folder (optional)

```python
from pathlib import Path


text_folder = Path(__file__).parent / "texts"
text_files = list(text_folder.glob("*.txt"))[:5]
documents_text = ""

for file_path in text_files:
    text = file_path.read_text(encoding="utf-8")
    documents_text += f"File: {file_path.name}\n{text}\n\n"
```

- `glob("*.txt")` finds only text files
- `[:5]` limits their number
- only read short, non-confidential files
- check `documents_text` and send all texts together in one API call

## Connect two conversation turns

```python
first_response = client.responses.create(
    model="gpt-6-luna",
    instructions=instructions,
    input="What is a Python list?",
    max_output_tokens=200,
)

second_response = client.responses.create(
    model="gpt-6-luna",
    instructions=instructions,
    previous_response_id=first_response.id,
    input="Give me an example.",
    max_output_tokens=200,
)

print(second_response.output_text)
```

`previous_response_id` connects the new request to the previous response. Pass
the `instructions` again with the new request.

## Keep costs small

- use short test inputs
- limit responses with `max_output_tokens`
- test loops without an API call first
- end chat loops with a clear word such as `quit`
- combine records in one call when you need a joint analysis

## Common problems

- missing key: is `OPENAI_API_KEY` set in the current terminal?
- `AuthenticationError`: check the key and replace it if it may be exposed
- `RateLimitError`: wait briefly or check the project limit
- `APIConnectionError`: check the internet connection
- empty or truncated response: check the input and `max_output_tokens`
- unsuitable response: make the instructions more concrete and test again

## Work safely

- never commit, share, or show API keys in screenshots
- do not send private, confidential, or sensitive data
- responses can be wrong and need human review
- do not automate important decisions about people

Read more:

- [OpenAI Python quickstart](https://developers.openai.com/api/docs/quickstart)
- [Text generation](https://developers.openai.com/api/docs/guides/text)
- [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
