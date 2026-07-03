import json
import os

FILE_NAME = "students.json"

# Load students from file
def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save students to file
def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

# Add Student
def add_student():
    sid = input("Enter Student ID: ")

    for student in students:
        if student["ID"] == sid:
            print("Student ID already exists!")
            return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    students.append({
        "ID": sid,
        "Name": name,
        "Age": age,
        "Course": course
    })

    save_students()
    print("Student added successfully!")

# View Students
def view_students():
    if not students:
        print("No student records found.")
        return

    print("\n------ Student Records ------")
    for student in students:
        print(f"ID     : {student['ID']}")
        print(f"Name   : {student['Name']}")
        print(f"Age    : {student['Age']}")
        print(f"Course : {student['Course']}")
        print("-" * 30)

# Search Student
def search_student():
    sid = input("Enter Student ID to search: ")

    for student in students:
        if student["ID"] == sid:
            print("\nStudent Found")
            print(student)
            return

    print("Student not found.")

# Update Student
def update_student():
    sid = input("Enter Student ID to update: ")

    for student in students:
        if student["ID"] == sid:
            student["Name"] = input("Enter New Name: ")
            student["Age"] = input("Enter New Age: ")
            student["Course"] = input("Enter New Course: ")

            save_students()
            print("Student updated successfully!")
            return

    print("Student not found.")

# Delete Student
def delete_student():
    sid = input("Enter Student ID to delete: ")

    for student in students:
        if student["ID"] == sid:
            students.remove(student)
            save_students()
            print("Student deleted successfully!")
            return

    print("Student not found.")

# Main Program
students = load_students()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank you for using Student Management System!")
        break
    else:
        print("Invalid choice! Please try again.")