# AI Lab – Process text with Python and the OpenAI API

- Try the `openai` Python package with the [Python assistant](./live/01-python-assistant.py). Once you can explain how it works, start your own project.
- Use the [OpenAI cheat sheet](./CHEATSHEET-EN.md) whenever you need a reference.

## OpenAI API and Python SDK

- The **OpenAI API** is an interface that lets your program use an AI model hosted by OpenAI. Your program sends a request over the internet. The model processes the input at OpenAI, and the API returns the response.
- The **Python SDK** is the `openai` package you install for this lab. SDK stands for *Software Development Kit*. The package provides Python methods that send your request to the API and make the response available as a Python object.
- Your program can use this to summarize texts, explain concepts, or give feedback on project ideas. The Python assistant explains a term you enter in the terminal.

For an example API call in Python, see the [OpenAI quickstart](https://developers.openai.com/api/docs/quickstart).

## 1. Try the Python assistant

- Open a terminal in the `python-ai-lab` folder.
- Set up the virtual environment and install the package.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

- Replace `your-key` with the course API key. Keep the key out of your code and Git.
- Start the Python assistant and enter a Python term such as `Dictionary`. The API call requires internet access and uses API credit.

```bash
export OPENAI_API_KEY="your-key"
python3 live/01-python-assistant.py
```

- If the example fails to start, see [Common problems](./CHEATSHEET-EN.md#common-problems).

## 2. Follow the flow in the code

- Open [the Python assistant script](./live/01-python-assistant.py) and follow your input through to the output.
- `OpenAI()` creates the client and reads the API key from `OPENAI_API_KEY`. `input()` reads your term from the terminal.
- `client.responses.create()` sends the request. `instructions` tells the Python assistant how to reply. The `input` parameter contains the text that includes your term.
- `response.output_text` returns the reply as a Python string. `print()` displays it in the terminal.
- See [Important parts](./CHEATSHEET-EN.md#important-parts) for the other parameters.
- For another Python example of `instructions` and `input`, see the [OpenAI guide to text generation](https://developers.openai.com/api/docs/guides/text#message-roles-and-instruction-following).

**Use the code to answer these three questions.**

- Where does the script read your term?
- What information is in `instructions`, and what does the model receive as `input`?
- How does the generated text get from the API response to the terminal?

## 3. Start the project

- Once you can answer the three questions, open the [project task](./project/task-en.md). You will draft replies to workshop emails. Keep working in the same terminal from the `python-ai-lab` folder.
- If you need help with the project, see [Plan instructions](./CHEATSHEET-EN.md#plan-instructions) or [One request per record](./CHEATSHEET-EN.md#one-request-per-record).
