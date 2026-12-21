"""Student management operations."""

from .models import Student, GraduateStudent
from .exceptions import (
    DuplicateStudentError,
    StudentNotFoundError
)
from .decorators import log_action, require_non_empty


class StudentManager:

    def __init__(self):
        self._students = {}

    @require_non_empty
    @log_action
    def add_student(
        self, student_id, name, age,
        course, marks, research_topic=None
    ):

        if student_id in self._students:
            raise DuplicateStudentError(
                f"Student ID '{student_id}' already exists."
            )

        if research_topic:
            student = GraduateStudent(
                student_id, name, age,
                course, marks, research_topic
            )
        else:
            student = Student(
                student_id, name, age, course, marks
            )

        self._students[student.student_id] = student

        return student

    def get_student(self, student_id):
        try:
            return self._students[student_id]

        except KeyError as exc:
            raise StudentNotFoundError(
                f"No student found with ID '{student_id}'."
            ) from exc

    @log_action
    def update_marks(self, student_id, marks):
        student = self.get_student(student_id)
        student.marks = marks

        return student

    @log_action
    def remove_student(self, student_id):
        self.get_student(student_id)
        del self._students[student_id]

    def search(self, keyword):
        keyword = keyword.casefold()

        return (
            student
            for student in self._students.values()
            if keyword in student.name.casefold()
            or keyword in student.course.casefold()
            or keyword in student.student_id.casefold()
        )

    def top_students(self, limit=3):
        return sorted(
            self._students.values(),
            reverse=True
        )[:limit]

    def __iter__(self):
        return iter(self._students.values())

    def __len__(self):
        return len(self._students)

    def to_list(self):
        return [
            student.to_dict()
            for student in self._students.values()
        ]

    @classmethod
    def from_list(cls, records):
        manager = cls()

        for record in records:

            if record.get("type") == "GraduateStudent":
                manager.add_student(
                    record["student_id"],
                    record["name"],
                    record["age"],
                    record["course"],
                    record["marks"],
                    record.get("research_topic", "")
                )
            else:
                manager.add_student(
                    record["student_id"],
                    record["name"],
                    record["age"],
                    record["course"],
                    record["marks"]
                )

        return manager