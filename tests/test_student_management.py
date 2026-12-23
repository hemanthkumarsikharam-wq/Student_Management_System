import json
import tempfile
import unittest
from pathlib import Path

from student_managemen.exceptions import ValidationError
from student_managemen.manager import StudentManager
from student_managemen.models import GraduateStudent, Student
from student_managemen.storage import load_students, save_students


class StudentManagementTests(unittest.TestCase):

    def test_student_properties_validate_and_normalize_values(self):
        student = Student("S1", "  Ada Lovelace  ", 20, "  Math  ", 95)

        self.assertEqual(student.name, "Ada Lovelace")
        self.assertEqual(student.course, "Math")

        with self.assertRaises(ValidationError):
            student.marks = 101

        with self.assertRaises(ValidationError):
            student.name = " "

    def test_graduate_student_overrides_role_and_display(self):
        student = GraduateStudent(
            "G1", "Grace Hopper", 22, "Computing", 92, "Compilers"
        )

        self.assertEqual(student.get_role(), "Graduate Student")
        self.assertIn("Research: Compilers", str(student))

    def test_manager_accepts_keyword_arguments_and_search_is_lazy(self):
        manager = StudentManager()
        manager.add_student(
            student_id="S1",
            name="Ada Lovelace",
            age=20,
            course="Mathematics",
            marks=95,
        )

        matches = manager.search("ada")
        self.assertEqual(next(matches).student_id, "S1")
        self.assertEqual(len(manager), 1)

    def test_json_storage_round_trip(self):
        manager = StudentManager()
        manager.add_student(
            "G1", "Grace Hopper", 22, "Computing", 92, "Compilers"
        )

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "students.json"
            save_students(manager, path)
            restored = load_students(path)

        student = restored.get_student("G1")
        self.assertIsInstance(student, GraduateStudent)
        self.assertEqual(student.research_topic, "Compilers")

    def test_invalid_json_records_raise_a_clear_error(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "students.json"
            path.write_text(
                json.dumps([{"student_id": "S1"}]),
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "Could not load"):
                load_students(path)


if __name__ == "__main__":
    unittest.main()
