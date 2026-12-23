"""Student models demonstrating OOP concepts."""

from abc import ABC, abstractmethod
from .exceptions import ValidationError


class Person(ABC):

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValidationError("Name cannot be empty.")

        self._name = value.strip()

    @abstractmethod
    def get_role(self):
        pass


class Student(Person):

    def __init__(self, student_id, name, age, course, marks):
        super().__init__(name, age)

        self.student_id = student_id
        self.course = course
        self.marks = marks

    @property
    def course(self):
        return self._course

    @course.setter
    def course(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValidationError("Course cannot be empty.")

        self._course = value.strip()

    @property
    def student_id(self):
        return self._student_id

    @student_id.setter
    def student_id(self, value):
        if not str(value).strip():
            raise ValidationError("Student ID cannot be empty.")

        self._student_id = str(value).strip()

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int) or not 1 <= value <= 120:
            raise ValidationError("Invalid age.")

        self._age = value

    @property
    def marks(self):
        return self._marks

    @marks.setter
    def marks(self, value):
        try:
            number = float(value)
        except (TypeError, ValueError) as exc:
            raise ValidationError("Marks must be numeric.") from exc

        if not 0 <= number <= 100:
            raise ValidationError("Marks must be between 0 and 100.")

        self._marks = number

    def get_role(self):
        return "Student"

    def grade(self):
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 50:
            return "D"
        else:
            return "F"

    # Magic methods

    def __str__(self):
        return (
            f"{self.student_id} | {self.name} | "
            f"{self.age} | {self.course} | "
            f"{self.marks:.1f} | {self.grade()}"
        )

    def __repr__(self):
        return (
            f"Student({self.student_id!r}, "
            f"{self.name!r}, {self.age}, "
            f"{self.course!r}, {self.marks})"
        )

    def __eq__(self, other):
        return (
            isinstance(other, Student)
            and self.student_id == other.student_id
        )

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented

        return self.marks < other.marks

    def to_dict(self):
        return {
            "type": self.__class__.__name__,
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "marks": self.marks
        }


class GraduateStudent(Student):

    def __init__(
        self, student_id, name, age,
        course, marks, research_topic
    ):
        super().__init__(
            student_id, name, age, course, marks
        )

        self.research_topic = research_topic

    @property
    def research_topic(self):
        return self._research_topic

    @research_topic.setter
    def research_topic(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValidationError("Research topic cannot be empty.")

        self._research_topic = value.strip()

    def get_role(self):
        return "Graduate Student"

    def __str__(self):
        return (
            f"{super().__str__()} | "
            f"Research: {self.research_topic}"
        )

    def to_dict(self):
        data = super().to_dict()
        data["research_topic"] = self.research_topic
        return data