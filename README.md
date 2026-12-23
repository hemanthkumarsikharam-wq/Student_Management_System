# Student Management System

A command-line application for managing student records. Student records are
stored as JSON in `student.json` in the project root.

## Features

- Add, list, search, update, and remove students.
- Display the three highest-scoring students.
- Store regular and graduate students, including graduate research topics.
- Validate record fields and report missing or invalid data.
- Load and save records as JSON.

## Python concepts in the application

| Concept | Demonstration |
| --- | --- |
| Classes and objects | `Student`, `GraduateStudent`, and `StudentManager` create and manage records. |
| Abstraction | `Person` is an abstract base class with the abstract `get_role` method. |
| Inheritance and polymorphism | `Student` and `GraduateStudent` extend `Person`; graduate records override role and display behavior. The CLI calls `get_role()` through the shared interface. |
| Encapsulation | Properties validate and store student fields in private-by-convention attributes such as `_marks` and `_course`. |
| Magic methods | Student formatting, equality, ordering, and manager iteration are implemented with `__str__`, `__eq__`, `__lt__`, `__iter__`, and `__len__`. |
| Decorators | `@require_non_empty` validates required inputs, and `@log_action` reports successful manager operations. |
| Iterators and generators | `StudentManager` is iterable; `search()` lazily yields matching records. |
| Modules and packages | The `student_managemen` package separates models, management operations, decorators, exceptions, and storage. |
| Exception handling | Custom management exceptions and validation errors are handled by the CLI and storage layer. |

## Run

Use Python 3.8 or newer:

```text
python main.py
```

The application creates `student.json` when records are first saved. To use a
different JSON file from Python, pass its path to `load_students()` or
`save_students()`.

## Tests

Run the focused unit tests with:

```text
python -m unittest discover -s tests -v
```
