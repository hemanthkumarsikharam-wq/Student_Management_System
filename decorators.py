"""Reusable decorators."""

from functools import wraps
from datetime import datetime


def log_action(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        result = function(*args, **kwargs)

        print(
            f"[{datetime.now():%Y-%m-%d %H:%M:%S}] "
            f"{function.__name__} completed"
        )

        return result

    return wrapper


def require_non_empty(function):
    @wraps(function)
    def wrapper(self, student_id, name, age, course, marks,
                *args, **kwargs):

        if not all(str(value).strip()
                   for value in (student_id, name, course)):
            raise ValueError("Fields cannot be empty.")

        return function(
            self, student_id, name, age, course,
            marks, *args, **kwargs
        )

    return wrapper