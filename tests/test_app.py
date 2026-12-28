import pytest

import app
from database import StudentDatabase

AMINA = ["1", "Amina", "0610000001", "Computing", "morning"]


@pytest.fixture
def database(tmp_path):
    return StudentDatabase(tmp_path / "test.db")


@pytest.fixture
def play(database, monkeypatch, capsys):
    """Run the program with typed answers, then return what it printed."""

    def _play(*answers):
        typed = iter([*answers, "5"])
        monkeypatch.setattr("builtins.input", lambda prompt="": next(typed))
        app.run(database)
        assert next(typed, None) is None, "the program did not use every answer"
        return capsys.readouterr().out

    return _play


def test_register_and_view(play):
    output = play("1", *AMINA, "2")
    assert "student registered successfully" in output
    assert "name: Amina" in output
    assert "shift: morning" in output


def test_records_are_kept_after_restart(play, database):
    play("1", *AMINA)
    assert StudentDatabase(database.path).get("1")["name"] == "Amina"


def test_duplicate_id_is_rejected(play, database):
    output = play("1", *AMINA, "1", "1")
    assert "already exists" in output
    assert len(database.list_all()) == 1


def test_required_fields_are_asked_again(play, database):
    output = play("1", "", "1", "   ", "Amina", "0610000001", "Computing", "morning")
    assert output.count("this field is required") == 2
    assert database.get("1")["name"] == "Amina"


def test_view_with_no_students(play):
    assert "no students registered yet" in play("2")


def test_update_keeps_blank_fields(play, database):
    play("1", *AMINA, "3", "1", "", "0619999999", "", "")
    student = database.get("1")
    assert student["phone"] == "0619999999"
    assert student["name"] == "Amina"


def test_update_unknown_student(play):
    assert "student not found" in play("3", "404")


def test_delete_after_confirmation(play, database):
    assert "deleted successfully" in play("1", *AMINA, "4", "1", "yes")
    assert database.list_all() == []


def test_delete_can_be_cancelled(play, database):
    assert "was not deleted" in play("1", *AMINA, "4", "1", "no")
    assert database.get("1") is not None


def test_delete_unknown_student(play):
    assert "student not found" in play("4", "404")


@pytest.mark.parametrize("choice", ["abc", "", "9", "-1"])
def test_invalid_menu_choice_does_not_crash(play, choice):
    assert "you can only choose 1-5" in play(choice)


def test_sql_in_input_is_stored_as_text(play, database):
    name = "x'); DROP TABLE students;--"
    play("1", "1", name, "061", "Computing", "morning")
    assert database.get("1")["name"] == name


def test_database_reports_duplicates_and_missing_records(database):
    student = dict(zip(("student_id", "name", "phone", "course", "shift"), AMINA))
    assert database.add(student) is True
    assert database.add(student) is False
    assert database.delete("404") is False
    assert database.delete("1") is True
