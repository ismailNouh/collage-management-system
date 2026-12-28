# College Management System

[![CI](https://github.com/ismailNouh/collage-management-system/actions/workflows/ci.yml/badge.svg)](https://github.com/ismailNouh/collage-management-system/actions/workflows/ci.yml)

A Python console program for managing student records. Records are saved in a local SQLite database, so they are kept after the program closes.

By Ismail Nouh Hudhuun.

## Features

- Register a student with an ID, name, phone, course and shift
- View all students
- Update a student, leaving any field unchanged
- Delete a student after confirmation
- Reject duplicate IDs, empty required fields and invalid menu choices

## Requirements

Python 3.11 or later. The program itself needs no other packages.

## Run it

```bash
git clone https://github.com/ismailNouh/collage-management-system.git
cd collage-management-system
python app.py
```

The first run creates `students.db` next to `app.py`.

## Example

```text
enter your choice 1-5: 1
====================
student registration
====================
enter student id: 1
enter student name: Amina
enter student phone: 0610000001
enter the course: Computing
enter the shift: morning
student registered successfully
```

## Structure

```text
app.py              Menu and user input
database.py         SQLite storage
tests/test_app.py   Automated tests
.github/            CI and dependency updates
```

`app.py` asks for input and prints results. All SQL is in `database.py`.

## Database

There is one table, `students`. All columns are required text.

| Column | Notes |
|---|---|
| `student_id` | Primary key, so each ID is unique |
| `name` | |
| `phone` | |
| `course` | |
| `shift` | |

## Run the tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

GitHub Actions runs the same tests on every pull request and every push to `main`.

## Security and privacy

- SQL queries use parameters, so typed text is never run as SQL.
- `students.db` is listed in `.gitignore`. Do not commit real student records.
- There is no login and the database is not encrypted. Anyone with access to the computer can read it.

## Limitations

- One user at a time, in the terminal
- Phone numbers, courses and shifts are not checked against a format or list
- No search, grades or attendance
