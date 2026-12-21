"""Custom exceptions."""

class StudentManagementError(Exception):
    pass


class StudentNotFoundError(StudentManagementError):
    pass


class DuplicateStudentError(StudentManagementError):
    pass


class ValidationError(StudentManagementError):
    pass