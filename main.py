from student import Student
from operations import *

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        try:
            name = input("Name: ")
            age = int(input("Age: "))
            course = input("Course: ")

            student = Student(name, age, course)
            add_student(student)

        except ValueError:
            print("Age must be a number")

    elif choice == "2":
        view_students()

    elif choice == "3":
        try:
            sid = int(input("Student ID: "))
            course = input("New Course: ")
            update_student(sid, course)
        except ValueError:
            print("Student ID must be a number")

    elif choice == "4":
        try:
            sid = int(input("Student ID: "))
            delete_student(sid)
        except ValueError:
            print("Student ID must be a number")

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please select 1–5.")
