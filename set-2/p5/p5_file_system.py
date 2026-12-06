<<<<<<< Updated upstream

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
=======
# Name: Marie Anthonette Rodrigueza | Section: IV-BSIT B | Activity: P5 | Date: 2026-12-05

from pathlib import Path

FILE_NAME = Path(__file__).with_name("students.txt")


def load_records():
    records = []
    try:
        with FILE_NAME.open("r", encoding="utf-8") as file:
            for line in file:
                parts = line.rstrip("\n").split("|")
                if len(parts) == 4:
                    records.append({"id": parts[0], "name": parts[1],
                                    "section": parts[2], "average": parts[3]})
    except FileNotFoundError:
        pass
    return records


def save_records(records):
    with FILE_NAME.open("w", encoding="utf-8") as file:
        for item in records:
            file.write(f"{item['id']}|{item['name']}|{item['section']}|{item['average']}\n")


def get_average():
    while True:
        try:
            value = float(input("General average (0-100): "))
            if 0 <= value <= 100:
                return value
            print("Average must be from 0 to 100.")
        except ValueError:
            print("Enter a numeric average.")


def add_record(records):
    student_id = input("Student ID: ").strip()
    if any(r["id"] == student_id for r in records):
        print("That ID already exists.")
        return
    name = input("Full name: ").strip()
    section = input("Course/Section: ").strip()
    average = get_average()
    records.append({"id": student_id, "name": name,
                    "section": section, "average": f"{average:.2f}"})
    save_records(records)
    print("Record saved.")


def display_records(records):
    if not records:
        print("No records yet.")
        return
    for r in records:
        print(f"{r['id']} | {r['name']} | {r['section']} | {r['average']}")


def search_record(records):
    student_id = input("ID to search: ").strip()
    for r in records:
        if r["id"] == student_id:
            print(r)
            return
    print("Student ID not found.")


def update_record(records):
    student_id = input("ID to update: ").strip()
    for r in records:
        if r["id"] == student_id:
            r["name"] = input(f"New name [{r['name']}]: ").strip() or r["name"]
            r["section"] = input(f"New course/section [{r['section']}]: ").strip() or r["section"]
            print("Enter the updated average.")
            r["average"] = f"{get_average():.2f}"
            save_records(records)
            print("Record updated.")
            return
    print("Student ID not found.")


def main():
    records = load_records()
    while True:
        print("\n1 Add 2 Display all 3 Search by ID 4 Update 5 Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_record(records)
        elif choice == "2":
            display_records(records)
        elif choice == "3":
            search_record(records)
        elif choice == "4":
            update_record(records)
        elif choice == "5":
            save_records(records)
            print("Saved. Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
>>>>>>> Stashed changes
