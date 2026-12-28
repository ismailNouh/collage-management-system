"""SQLite storage for student records."""

import sqlite3
from contextlib import closing
from pathlib import Path

DEFAULT_DB_PATH = Path(__file__).with_name("students.db")

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,
    name       TEXT NOT NULL,
    phone      TEXT NOT NULL,
    course     TEXT NOT NULL,
    shift      TEXT NOT NULL
)
"""


class StudentDatabase:
    def __init__(self, path=DEFAULT_DB_PATH):
        self.path = path
        with closing(self._connect()) as connection, connection:
            connection.execute(CREATE_TABLE)

    def _connect(self):
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        return connection

    def add(self, student):
        """Save a new student. Return False if the ID is already used."""
        try:
            with closing(self._connect()) as connection, connection:
                connection.execute(
                    "INSERT INTO students (student_id, name, phone, course, shift) "
                    "VALUES (:student_id, :name, :phone, :course, :shift)",
                    student,
                )
        except sqlite3.IntegrityError:
            return False
        return True

    def get(self, student_id):
        """Return one student as a dictionary, or None."""
        with closing(self._connect()) as connection:
            row = connection.execute(
                "SELECT * FROM students WHERE student_id = ?", (student_id,)
            ).fetchone()
        return dict(row) if row else None

    def list_all(self):
        """Return all students in the order they were registered."""
        with closing(self._connect()) as connection:
            rows = connection.execute("SELECT * FROM students ORDER BY rowid").fetchall()
        return [dict(row) for row in rows]

    def update(self, student):
        """Replace the details of an existing student."""
        with closing(self._connect()) as connection, connection:
            connection.execute(
                "UPDATE students SET name = :name, phone = :phone, "
                "course = :course, shift = :shift WHERE student_id = :student_id",
                student,
            )

    def delete(self, student_id):
        """Delete a student. Return False if the ID does not exist."""
        with closing(self._connect()) as connection, connection:
            cursor = connection.execute(
                "DELETE FROM students WHERE student_id = ?", (student_id,)
            )
            return cursor.rowcount > 0
