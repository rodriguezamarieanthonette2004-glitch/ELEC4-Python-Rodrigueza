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
