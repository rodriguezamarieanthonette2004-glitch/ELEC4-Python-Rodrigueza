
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


