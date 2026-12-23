
"""JSON and CSV file storage."""

import json
import csv
from pathlib import Path

from .manager import StudentManager


DATA_DIR = Path("data")
JSON_FILE = DATA_DIR / "students.json"
CSV_FILE = DATA_DIR / "students.csv"

CSV_FIELDS = [
    "type",
    "student_id",
    "name",
    "age",
    "course",
    "marks",
    "research_topic"
]


def save_students(manager, file_path=JSON_FILE):

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    records = manager.to_list()

    # Save records to JSON
    with Path(file_path).open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)

    # Save the same records to CSV
    with CSV_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=CSV_FIELDS
        )

        writer.writeheader()

        for record in records:
            writer.writerow({
                "type": record.get("type", "Student"),
                "student_id": record.get("student_id", ""),
                "name": record.get("name", ""),
                "age": record.get("age", ""),
                "course": record.get("course", ""),
                "marks": record.get("marks", ""),
                "research_topic": record.get("research_topic", "")
            })

    print("Students saved successfully to JSON and CSV!")


def load_students(file_path=JSON_FILE):

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    path = Path(file_path)

    if not path.exists():
        manager = StudentManager()
        save_students(manager, file_path)
        return manager

    try:
        with path.open("r", encoding="utf-8") as file:
            records = json.load(file)

        if not isinstance(records, list):
            raise ValueError("JSON data must contain a list.")

        manager = StudentManager.from_list(records)

        # Automatically create/update CSV from JSON records
        save_students(manager, file_path)

        return manager

    except (json.JSONDecodeError, OSError) as error:
        raise ValueError(
            f"Unable to load student records: {error}"
        ) from error
