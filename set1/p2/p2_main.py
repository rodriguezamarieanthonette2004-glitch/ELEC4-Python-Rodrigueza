
# Name: MARIE ANTHONETTE RODRIGUEZA
# Section: IV-BSIT B
# Activity: P2 - Main Program
# Date: November 25, 2026

import set1.p2.student_utils as student_utils
from datetime import datetime

grades = []

print("===== STUDENT GRADE REPORT =====")

while True:
    try:
        grade = float(input("Enter a grade (0-100): "))

        if 0 <= grade <= 100:
            grades.append(grade)
        else:
            print("Grade must be from 0 to 100.")

    except ValueError:
        print("Invalid input. Enter a number.")

    more = input("Add another grade? (y/n): ").lower()

    if more != "y":
        break

if grades:
    print("\n===== RESULTS =====")
    print("Grades:", grades)
    print("Average:", round(student_utils.calculate_average(grades), 2))
    print("Highest:", student_utils.get_highest(grades))
    print("Lowest:", student_utils.get_lowest(grades))
    print("Status:", student_utils.determine_status(grades))
    print("Report generated:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
else:
    print("No grades entered.")
