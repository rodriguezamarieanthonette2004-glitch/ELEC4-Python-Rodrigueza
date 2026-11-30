
# Name: YOUR FULL NAME
# Section: IV-BSIT __
# Activity: P3 - Student Record Manager
# Date: November 2026

students = []
student_set = set()


def add_student():
    name = input("Enter student name: ").strip()

    if name.lower() in student_set:
        print("Student already exists!")
    elif name:
        students.append(name)
        student_set.add(name.lower())
        print("Student added successfully.")
    else:
        print("Name cannot be empty.")


def remove_student():
    name = input("Enter name to remove: ").strip()

    for student in students:
        if student.lower() == name.lower():
            students.remove(student)
            student_set.remove(student.lower())
            print("Student removed.")
            return

    print("Student not found.")


def search_student():
    keyword = input("Enter name to search: ").lower()

    found = [s for s in students if keyword in s.lower()]

    if found:
        print("\nSearch results:")
        for student in found:
            print(student)
    else:
        print("No matching student found.")


