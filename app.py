# name: Ismail Nouh Hudhuun
# date: 22/5/2026
"""College management system: a console program for student records."""

from database import StudentDatabase

LINE = "===================="


def print_title(title):
    print(LINE)
    print(title)
    print(LINE)


def ask_required(prompt):
    """Ask until the user types something other than spaces."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("this field is required")


def menu():
    print("1. register student")
    print("2. view students")
    print("3. update student")
    print("4. delete student")
    print("5. exit the program")


def register_student(database):
    print_title("student registration")
    student_id = ask_required("enter student id: ")
    if database.get(student_id):
        print("a student with this id already exists")
        return

    student = {
        "student_id": student_id,
        "name": ask_required("enter student name: "),
        "phone": ask_required("enter student phone: "),
        "course": ask_required("enter the course: "),
        "shift": ask_required("enter the shift: "),
    }
    if database.add(student):
        print("student registered successfully")
    else:
        print("a student with this id already exists")


def view_students(database):
    print_title("all students")
    students = database.list_all()
    if not students:
        print("no students registered yet")
        return

    for student in students:
        print(f"student id: {student['student_id']}")
        print(f"name: {student['name']}")
        print(f"phone: {student['phone']}")
        print(f"course: {student['course']}")
        print(f"shift: {student['shift']}")
        print(LINE)


def update_student(database):
    print_title("update student")
    student = database.get(input("enter student id you want to update: ").strip())
    if student is None:
        print("student not found")
        return

    print("leave blank if you don't want to update")
    for field in ("name", "phone", "course", "shift"):
        new_value = input(f"enter new {field}: ").strip()
        if new_value:
            student[field] = new_value

    database.update(student)
    print("student has been updated successfully")


def delete_student(database):
    print_title("delete student")
    student = database.get(input("enter student id you want to delete: ").strip())
    if student is None:
        print("student not found")
        return

    answer = input(f"delete {student['name']} permanently? (yes/no): ")
    if answer.strip().lower() not in ("yes", "y"):
        print("student was not deleted")
        return

    database.delete(student["student_id"])
    print("student has been deleted successfully")


def run(database):
    actions = {
        "1": register_student,
        "2": view_students,
        "3": update_student,
        "4": delete_student,
    }
    print("college management system")
    while True:
        menu()
        choice = input("enter your choice 1-5: ").strip()
        if choice == "5":
            print("exit the program")
            return
        if choice in actions:
            actions[choice](database)
        else:
            print("you can only choose 1-5")


if __name__ == "__main__":
    try:
        run(StudentDatabase())
    except (KeyboardInterrupt, EOFError):
        print("\nexit the program")
