def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def show_menu():
    print()
    print("Select the operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("0. Exit")

def read_number(message):
    while True:
        try:
            number = float(input(message))
        except ValueError:
            print("Error: please enter a valid number.")
        else:
            return number

def calculator():
    while True:
        show_menu()
        choice = input("Enter your choice (1/2/3/4/0): ").strip()

        if choice == "0":
            print("Closing the calculator. See you!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid option! Try again.")
            continue

        first = read_number("Enter the first number: ")
        second = read_number("Enter the second number: ")

        if choice == "1":
            print("Result:", add(first, second))
        elif choice == "2":
            print("Result:", subtract(first, second))
        elif choice == "3":
            print("Result:", multiply(first, second))
        else:
            try:
                result = divide(first, second)
            except ZeroDivisionError:
                print("Error: you cannot divide by zero!")
            else:
                print("Result:", result)

calculator()
