"""Application logging."""

import logging
from pathlib import Path


def setup_logger():

    log_directory = Path("logs")
    log_directory.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("StudentManagement")
    logger.setLevel(logging.INFO)

    if not logger.handlers:

        handler = logging.FileHandler(
            log_directory / "app.log",
            encoding="utf-8"
        )

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


logger = setup_logger()