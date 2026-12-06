
# Name: MARIE ANTHONETTE RODRIGUEZA
# Section: IV-BSIT B
# Activity: P5 - Student Information File System

import os

FILE_NAME = "students.txt"
students = []


def load_records():
    students.clear()

    if not os.path.exists(FILE_NAME):
        return

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) == 4:
                    students.append({
                        "id": parts[0],
                        "name": parts[1],
                        "course": parts[2],
                        "average": parts[3]
                    })
    except Exception as error:
        print("Error loading file:", error)


def save_records():
    try:
        with open(FILE_NAME, "w") as file:
            for student in students:
                line = (
                    student["id"] + "|" +
                    student["name"] + "|" +
                    student["course"] + "|" +
                    student["average"] + "\n"
                )
                file.write(line)
    except Exception as error:
        print("Error saving file:", error)


def add_student():
    student_id = input("Student ID: ")

    if any(s["id"] == student_id for s in students):
        print("ID already exists.")
        return

    name = input("Full name: ")
    course = input("Course/Section: ")

    try:
        average = float(input("General average: "))
    except ValueError:
        print("Invalid average.")
        return

    students.append({
        "id": student_id,
        "name": name,
        "course": course,
        "average": str(average)
    })

    save_records()
    print("Student saved.")


def display_students():
    if not students:
        print("No student records.")
        return

    for student in students:
        print("\nID:", student["id"])
        print("Name:", student["name"])
        print("Course:", student["course"])
        print("Average:", student["average"])


def search_student():
    student_id = input("Enter student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent found:")
            print(student)
            return

    print("Student not found.")


def update_student():
    student_id = input("Enter ID to update: ")

    for student in students:
        if student["id"] == student_id:
            print("Leave blank to keep the old value.")

            new_name = input("New name: ")
            new_course = input("New course/section: ")
            new_average = input("New average: ")

            if new_name:
                student["name"] = new_name

            if new_course:
                student["course"] = new_course

            if new_average:
                try:
                    student["average"] = str(float(new_average))
                except ValueError:
                    print("Invalid average. Average unchanged.")

            save_records()
            print("Record updated.")
            return

    print("Student not found.")


load_records()

while True:
    print("\n===== STUDENT FILE SYSTEM =====")
    print("1. Add Student")
    print("2. Display All")
    print("3. Search by ID")
    print("4. Update Student")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        print("Records saved. Goodbye!")
        break
    else:
        print("Invalid choice.")
