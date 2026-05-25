#name:ismail Nouh  Hudhuun
#date: 22/5/2026

students = []
print("college management system")

def menu ():
    print("1. Register student")
    print("2. view student")
    print("3. update student")
    print("4. delete student")
    print( "5.exit the program")




def  register_student():
    print("====================")
    print("student registration")
    print("===================")
    student_id= input("enter student id:")
    name = input("enter student name:")
    phone = input("enter student phone:")
    course = input("enter the course:")
    shift = input("enter the shift:")

    student = {
        "student_id": student_id,
        "name": name,
        "phone": phone,
        "course": course,
        "shift": shift
    }
    students.append(student)
    print("student registered successfully")



def view_student():
    print("====================")
    print("All student")
    print("====================")

    for student in students:
        print(f"student id: {student['student_id']}")
        print(f"name: {student['name']}")
        print(f"phone: {student['phone']}")
        print(f"course: {student['course']}")
        print(f"shift: {student['shift']}")
        print("====================")

def update_student():
    print("====================")
    print("update student")
    print("====================")

    student_id = input("enter student id you want to update:")

    for student in students:
        if student["student_id"] == student_id:

            print("leave blank if you don't want to update")

            new_name = input("enter new name:")
            new_phone = input("enter new phone:")
            new_course = input("enter new course:")
            new_shift = input("enter new shift:")

            if new_name != "":
                student["name"] = new_name

            if new_phone != "":
                student["phone"] = new_phone

            if new_course != "":
                student["course"] = new_course

            if new_shift != "":
                student["shift"] = new_shift

            print("student has been updated successfully")
            return

    print("student not found")





def delete_student():
    print("====================")
    print("delete student")
    print("====================")
    student_id = input("enter student id you want to delete:")
    for student in students:
        if student["student_id"] == student_id:
            students.remove(student)
            print("student has been deleted successfully")



while True:
    menu()
    choice = int(input("enter your choice 1-5:"))

    if choice == 1:
        register_student()
    elif choice == 2:
        view_student()
    elif choice == 3:
        update_student()
    elif choice == 4:
        delete_student()
    elif choice == 5:
        print("exit the program")
        break
    else:
        print("you can only choose 1-5")


