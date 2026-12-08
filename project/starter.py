from pathlib import Path


project_dir = Path(__file__).parent
input_path = project_dir / "data" / "emails.json"
output_dir = project_dir / "output"

# 1. Read the emails and check the number of records and subjects.
# 2. Collect one dictionary per draft with the email ID and reply text.
# 3. Save each draft as its own text file.
