# Name: Marie Anthonette Rodrigueza | Section: IV-BSIT B | Activity: P5 | Date: 2026-12-05

from pathlib import Path

FILE_NAME = Path(__file__).with_name("students.txt")
students = []


def load_records():
    records = []
    try:
        with FILE_NAME.open("r", encoding="utf-8") as file:
            for line in file:
                parts = line.rstrip("\n").split("|")
                if len(parts) == 4:
                    records.append({
                        "id": parts[0],
                        "name": parts[1],
                        "section": parts[2],
                        "average": parts[3],
                    })
    except FileNotFoundError:
        pass
    except OSError as error:
        print("Error loading file:", error)

    students[:] = records
    return records


def save_records(records=None):
    records = students if records is None else records
    try:
        with FILE_NAME.open("w", encoding="utf-8") as file:
            for item in records:
                section = item.get("section", item.get("course", ""))
                file.write(
                    f"{item['id']}|{item['name']}|{section}|{item['average']}\n"
                )
    except OSError as error:
        print("Error saving file:", error)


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
    if not student_id:
        print("Student ID cannot be empty.")
        return
    if any(record["id"] == student_id for record in records):
        print("That ID already exists.")
        return

    name = input("Full name: ").strip()
    section = input("Course/Section: ").strip()
    average = get_average()
    records.append({
        "id": student_id,
        "name": name,
        "section": section,
        "average": f"{average:.2f}",
    })
    save_records(records)
    print("Record saved.")


def display_records(records):
    if not records:
        print("No records yet.")
        return
    for record in records:
        section = record.get("section", record.get("course", ""))
        print(
            f"{record['id']} | {record['name']} | "
            f"{section} | {record['average']}"
        )


def search_record(records):
    student_id = input("ID to search: ").strip()
    for record in records:
        if record["id"] == student_id:
            print(record)
            return
    print("Student ID not found.")


def update_record(records):
    student_id = input("ID to update: ").strip()
    for record in records:
        if record["id"] == student_id:
            record["name"] = (
                input(f"New name [{record['name']}]: ").strip()
                or record["name"]
            )
            old_section = record.get("section", record.get("course", ""))
            record["section"] = (
                input(
                    f"New course/section [{old_section}]: "
                ).strip()
                or old_section
            )
            record.pop("course", None)
            print("Enter the updated average.")
            record["average"] = f"{get_average():.2f}"
            save_records(records)
            print("Record updated.")
            return
    print("Student ID not found.")


# Compatibility names for the original version of this activity.
def add_student():
    add_record(students)


def display_students():
    display_records(students)


def search_student():
    search_record(students)


def update_student():
    update_record(students)


def main():
    records = load_records()
    while True:
        print("\n===== STUDENT FILE SYSTEM =====")
        print("1. Add Student")
        print("2. Display All")
        print("3. Search by ID")
        print("4. Update Student")
        print("5. Exit")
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
            print("Records saved. Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
