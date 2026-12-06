
# Name: MARIE ANTHONETTE RODRIGUEZA
# Section: IV-BSIT B
# Activity: P3 - Student Record Manager
# Date: November 28, 2026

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
        

def display_students():
    if not students:
        print("No students recorded.")
        return

    print("\n===== STUDENT LIST =====")
    sorted_students = sorted(students, key=str.lower)

    for number, student in enumerate(sorted_students, start=1):
        print(f"{number}. {student}")

    print("Total students:", len(students))


while True:
    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Search Student")
    print("4. Display All")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        remove_student()
    elif choice == "3":
        search_student()
    elif choice == "4":
        display_students()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")

# LIST vs SET:
# A list stores the student names and allows us to display and sort them.
# A set stores lowercase versions of names so we can quickly check
# whether a student already exists.
# Lists can contain duplicates, while sets only store unique values.
# We use both to manage the student records and prevent duplicate names.


