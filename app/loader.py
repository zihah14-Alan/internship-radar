import csv
from pathlib import Path
from app.models import Posting
from pydantic import ValidationError

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "postings.csv"

def load_postings(path: Path = DATA_PATH) -> list[Posting]:
    postings = []

    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError("CSV file is empty")

        required_columns = set(Posting.model_fields)
        actual_columns = set(reader.fieldnames)
        missing_columns = required_columns - actual_columns

        if missing_columns:
            raise ValueError(f"Missing columns: {', '.join(sorted(missing_columns))}")

        for line_num, row in enumerate(reader, start=2):
            if None in row.values():
                raise ValueError(f"Missing fields at CSV line {line_num}")
            for field in ["grad_window_quote", "auth_quote"]:
                if (row[field].strip() == ""):
                    row[field] = None

            try:
                posting = Posting.model_validate(row)
            except ValidationError as e:
                raise ValueError(f"Invalid posting at CSV line {line_num}: {e}") from e
            
            postings.append(posting)

    return postings