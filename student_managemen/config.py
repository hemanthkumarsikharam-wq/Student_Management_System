"""Configuration management."""

import json
from pathlib import Path

CONFIG_FILE = Path("config.json")

DEFAULT_CONFIG = {
    "csv_file": "data/students.csv",
    "json_file": "data/students.json",
    "top_students_limit": 3
}


def load_config():

    if not CONFIG_FILE.exists():
        save_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG.copy()

    with CONFIG_FILE.open("r", encoding="utf-8") as file:
        config = json.load(file)

    for key, value in DEFAULT_CONFIG.items():
        config.setdefault(key, value)

    if not isinstance(config["top_students_limit"], int):
        raise ValueError("Top students limit must be an integer.")

    if config["top_students_limit"] < 1:
        raise ValueError("Top students limit must be positive.")

    return config


def save_config(config):

    with CONFIG_FILE.open("w", encoding="utf-8") as file:
        json.dump(config, file, indent=4)