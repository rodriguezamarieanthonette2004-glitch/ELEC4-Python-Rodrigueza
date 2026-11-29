
# Name: YOUR FULL NAME
# Section: IV-BSIT __
# Activity: P1 - Student Grade Calculator
# Date: November 2026

grades = []


def enter_grades():
    grades.clear()
    print("\nEnter 5 grades (0-100).")

    for i in range(5):
        while True:
            try:
                grade = float(input(f"Enter grade {i + 1}: "))
                if 0 <= grade <= 100:
                    grades.append(grade)
                    break
                else:
                    print("Grade must be from 0 to 100.")
            except ValueError:
                print("Invalid input. Enter a number only.")


def compute_average(grades):
    return sum(grades) / len(grades)


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)


def check_status(grades):
    average = compute_average(grades)
    if average >= 75:
        return "PASSED"
    else:
        return "FAILED"


def show_results():
    if not grades:
        print("Please enter grades first.")
        return

    print("\n--- GRADE RESULTS ---")
    print("Grades:", grades)
    print("Average:", round(compute_average(grades), 2))
    print("Highest:", get_highest(grades))
    print("Lowest:", get_lowest(grades))
    print("Status:", check_status(grades))


while True:
    print("\n===== STUDENT GRADE CALCULATOR =====")
    print("1. Enter Grades")
    print("2. View Results")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        enter_grades()
    elif choice == "2":
        show_results()
    elif choice == "3":
        print("Program ended.")
        break
    else:
        print("Invalid choice. Try again.")

# LOCAL vs GLOBAL VARIABLE:
# The grades list is a global variable because it is declared outside
# the functions and can be accessed by different functions.
# Variables created inside a function are local variables because
# they can only be used within that function.
# For example, average inside check_status is a local variable.

