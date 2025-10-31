## Define all the functions being used
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero!"
    return x / y


# Main calculator loop
while True:
    # Ask the user what operation they want to perform
    while True:
        decision = input(
            "What operation would you like to perform?\n"
            "1 = Addition\n"
            "2 = Subtraction\n"
            "3 = Multiplication\n"
            "4 = Division\n"
            "5 = Exit Calculator\n: "
        )

        if not decision.isdigit():
            print("Invalid input. Please enter a number between 1 and 5.")
            continue

        decision = int(decision)

        if decision not in range(1, 6):
            print("Out of range. Please enter a number between 1 and 5.")
        else:
            break

    # Exit condition
    if decision == 5:
        print("Calculator turned off. Goodbye!")
        break

    # Get both numbers
    while True:
        try:
            x = float(input("Enter your first number:\n: "))
            break
        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            y = float(input("Enter your second number:\n: "))
            break
        except ValueError:
            print("Please enter a valid number.")

    # Perform the operation
    if decision == 1:
        print("Result:", add(x, y))
    elif decision == 2:
        print("Result:", subtract(x, y))
    elif decision == 3:
        print("Result:", multiply(x, y))
    elif decision == 4:
        print("Result:", divide(x, y))

    print("-" * 40)  # separator for readability
