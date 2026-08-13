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
