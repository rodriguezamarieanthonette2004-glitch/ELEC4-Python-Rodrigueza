# Name: Marie Anthonette Rodrigueza | Section: IV-BSIT B | Activity: P6 | Date: 2026-12-05

# Base case: 0! and 1! are 1. Recursive call: n * factorial(n-1).
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base cases: F(0)=0 and F(1)=1. Recursive call: F(n-1)+F(n-2).
def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: sum up to 0 is 0. Recursive call: n + sum_numbers(n-1).
def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: empty list means not found. Recursive call: search the remaining list.
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def read_integer(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Enter a whole number.")


def main():
    while True:
        print("\n1 Factorial 2 Fibonacci 3 Sum 4 Search list 5 Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            n = read_integer("Non-negative integer: ")
            if n < 0:
                print("Enter 0 or greater.")
            else:
                print(f"{n}! =", factorial(n))
        elif choice == "2":
            n = read_integer("Number of terms (1 or more): ")
            if n < 1:
                print("Enter at least 1.")
            else:
                print([fibonacci(i) for i in range(n)])
        elif choice == "3":
            n = read_integer("Non-negative integer: ")
            if n < 0:
                print("Enter 0 or greater.")
            else:
                print("Sum =", sum_numbers(n))
        elif choice == "4":
            raw = input("Enter comma-separated items: ")
            items = [part.strip() for part in raw.split(",")]
            target = input("Value to find: ").strip()
            print("Found:", search(items, target))
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
