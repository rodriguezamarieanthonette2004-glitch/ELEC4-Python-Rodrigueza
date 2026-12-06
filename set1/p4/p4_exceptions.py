# Name: MARIE ANTHONETTE RODRIGUEZA
# Section: IV-BSIT B
# Activity: P4 - Safe Menu Program
# Date: November 29, 2026

def divide_numbers():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 / num2

    except ValueError:
        print("Error: Please enter numbers only.")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    else:
        print("Result:", result)

    finally:
        print("Division operation finished.")

def open_file():
    filename = input("Enter filename to open: ")

    try:
        with open(filename, "r") as file:
            content = file.read()

    except FileNotFoundError:
        print("Error: File not found.")

    except PermissionError:
        print("Error: You do not have permission to open this file.")

    else:
        print("\n===== FILE CONTENTS =====")
        print(content)

    finally:
        print("File operation finished.")

while True:
    print("\n===== SAFE MENU PROGRAM =====")
    print("1. Divide Numbers")
    print("2. Open a File")
    print("3. Exit")

    try:
        choice = int(input("Choose an option: "))

        if choice == 1:
            divide_numbers()
        elif choice == 2:
            open_file()
        elif choice == 3:
            print("Program ended.")
            break
        else:
            print("Invalid menu choice. Choose 1-3.")

    except ValueError:
        print("Invalid choice. Enter a number.")

    finally:
        print("Menu cycle completed.")
