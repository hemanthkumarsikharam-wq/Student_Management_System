"""Reusable decorators."""

from functools import wraps
from datetime import datetime
from inspect import signature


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
    def wrapper(self, *args, **kwargs):
        bound_arguments = signature(function).bind(
            self, *args, **kwargs
        )
        values = bound_arguments.arguments

        if any(
            values[field] is None or not str(values[field]).strip()
            for field in ("student_id", "name", "course")
        ):
            raise ValueError("Fields cannot be empty.")

        return function(self, *args, **kwargs)

    return wrapper