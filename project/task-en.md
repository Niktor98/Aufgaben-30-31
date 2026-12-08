# AI Lab – Draft replies to workshop emails

The workshop team receives recurring questions by email. An export provides those emails in a JSON file. Your script drafts a reply to each email and saves it in its own text file. The team reviews the drafts and sends the replies.

```text
Email export → Python script → one API call per email → one text file per draft
```

## 1. Read the JSON file

- Open [`data/emails.json`](./data/emails.json).
- The square brackets enclose a list.
- Each email appears inside curly braces and becomes a Python dictionary with `id`, `subject`, and `body`.
- With `requests`, you used `response.json()` to turn JSON from a web response into Python data.
- For a local file, open it and pass it to `json.load()`.
- Here the result is also a list of dictionaries.
- Import `json` at the top of [`starter.py`](./starter.py).
- The starter already defines `input_path` as the path to the JSON file.
- Add this block below the paths.
- The `with` block closes the file automatically after reading it.

```python
with input_path.open(encoding="utf-8") as json_file:
    emails = json.load(json_file)
```

- Print the number of emails and loop over the list to print every subject line.
- In the `python-ai-lab` folder, run the script from the same terminal you used for the Python assistant.
- This lets you check that the file loads before making an API call.

```bash
python3 project/starter.py
```

## 2. Generate one draft per email

Use these facts about the fictional workshop.

- The workshop takes place online on Saturday from 10 a.m. to noon.
- Participation is free.
- The workshop is for people with no prior Python experience.
- Whether there will be a recording is still open.

- Write one set of `instructions` for the model.
- Include the known workshop facts and ask for a short, friendly reply in German.
- For open questions, the draft should make clear what the team still needs to check.
- Create the OpenAI client once before the loop.
- Inside the loop, build one `input` string from each email's subject and body.
- Make one API call for that email using `gpt-6-luna`.
- Use the same `instructions` for all emails.
- See [Plan instructions](../CHEATSHEET-EN.md#plan-instructions) and [One request per record](../CHEATSHEET-EN.md#one-request-per-record) for examples.

### Collect the drafts

Collect the drafts in a list of dictionaries, just like the emails you loaded.

- Create an empty list named `drafts` before the loop.
- After each API call, create a dictionary with two entries.
  - Store the original email's ID under `id`.
  - Store the reply from `response.output_text` under `text`.
- Add each dictionary to the list with `append()`.

## 3. Save and review the drafts

### Save the drafts

Use the email ID as the file name, for example `M-01.txt`.

- Check where `output_dir` points in the starter.
- Create the output folder with `output_dir.mkdir(exist_ok=True)`.
- After the API calls, go through the `drafts` list in a second loop.
- Use this block inside the second loop for the current `draft`.

```python
file_path = output_dir / f"{draft['id']}.txt"
file_path.write_text(draft["text"], encoding="utf-8")
```

### Review the results

Run the script again from the `python-ai-lab` folder in the same terminal you used for the Python assistant.

```bash
python3 project/starter.py
```

- Open the `project/output/` folder.
- Check that each email has exactly one file named after its ID.
- Compare the drafts with the original emails.
  - `M-01.txt` should confirm that participation is free.
  - `M-02.txt` should explain that the workshop is online and suitable for beginners.
  - `M-03.txt` should leave open whether there will be a recording.

### Try more emails

- Add more fictional emails with new IDs such as `M-04` to the JSON file.
- Check that each additional email gets its own file.
