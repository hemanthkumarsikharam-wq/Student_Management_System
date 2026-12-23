"""Student data validation."""

import re
from .exceptions import ValidationError


def validate_student(student_id, name, age, course, marks):

    if not str(student_id).strip():
        raise ValidationError("Student ID is required.")

    if not re.fullmatch(r"[A-Za-z0-9_-]+", str(student_id)):
        raise ValidationError("Invalid Student ID.")

    if not str(name).strip():
        raise ValidationError("Student name is required.")

    if not isinstance(age, int) or not 1 <= age <= 120:
        raise ValidationError("Age must be between 1 and 120.")

    if not str(course).strip():
        raise ValidationError("Course is required.")

    try:
        marks = float(marks)
    except (ValueError, TypeError) as exc:
        raise ValidationError("Marks must be numeric.") from exc

    if not 0 <= marks <= 100:
        raise ValidationError("Marks must be between 0 and 100.")

    return True