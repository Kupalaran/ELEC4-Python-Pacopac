# Name:     Pacopac Ace M.
# Section:  IV-BSIT A
# Activity: P6 - Recursion Toolkit
# Date:     2026-12-05

# No loops are used inside the recursive functions below.


# Base case:      n is 0 or 1 -> return 1
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case:      n is 0 -> return 0, n is 1 -> return 1
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case:      n is 0 -> return 0 (nothing left to add)
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case 1:    the list is empty -> return False (target not found)
# Base case 2:    the first item is the target -> return True
# Recursive call: search(items[1:], target) - search the rest of the list
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


# Helper: prints the first n Fibonacci terms recursively (also no loop)
# Base case:      index has reached n -> stop
# Recursive call: show_fibonacci_terms(n, index + 1)
def show_fibonacci_terms(n, index=0):
    if index >= n:
        print()
        return
    print(fibonacci(index), end=" ")
    show_fibonacci_terms(n, index + 1)


# ---------- Input helper ----------

def read_whole_number(prompt, minimum, maximum):
    while True:
        try:
            n = int(input(prompt))
            if minimum <= n <= maximum:
                return n
            print(f"Please enter a number from {minimum} to {maximum}.")
        except ValueError:
            print("Please enter a whole number.")


# ---------- Menu ----------

def main():
    while True:
        print("\n=== Recursion Toolkit - Your Name ===")
        print("[1] Factorial")
        print("[2] Fibonacci")
        print("[3] Sum of 1 to n")
        print("[4] Search a list")
        print("[5] Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            n = read_whole_number("Enter n (0-500): ", 0, 500)
            print(f"{n}! = {factorial(n)}")

        elif choice == "2":
            # capped at 25 because plain recursive Fibonacci gets very slow
            n = read_whole_number("Enter n (1-25): ", 1, 25)
            print(f"fibonacci({n}) = {fibonacci(n)}   (the sequence starts at fibonacci(0) = 0)")
            print(f"First {n} terms: ", end="")
            show_fibonacci_terms(n)

        elif choice == "3":
            n = read_whole_number("Enter n (0-500): ", 0, 500)
            print(f"Sum of 1 to {n} = {sum_numbers(n)}")

        elif choice == "4":
            text = input("Enter list items separated by commas: ")
            items = [item.strip() for item in text.split(",") if item.strip()]
            target = input("Enter the value to search for: ").strip()
            print(f"List: {items}")
            if search(items, target):
                print(f"Found: '{target}' is in the list.")
            else:
                print(f"Not found: '{target}' is not in the list.")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 5.")


main()