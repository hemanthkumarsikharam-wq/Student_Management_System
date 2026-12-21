"""JSON file storage."""

import json
from pathlib import Path

from .manager import StudentManager

DEFAULT_FILE = Path("data/students.json")


def save_students(manager, file_path=DEFAULT_FILE):

    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(
            manager.to_list(),
            file,
            indent=4
        )


def load_students(file_path=DEFAULT_FILE):

    path = Path(file_path)

    if not path.exists():
        return StudentManager()

    try:
        with path.open("r", encoding="utf-8") as file:
            records = json.load(file)

        if not isinstance(records, list):
            raise ValueError("Student data must be a JSON list.")

        return StudentManager.from_list(records)

    except (json.JSONDecodeError, OSError) as exc:
        raise ValueError(
            f"Could not load student data: {exc}"
        ) from exc