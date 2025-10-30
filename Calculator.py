#Define all the functions being used
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    return x / y

#Asks the user for input of the first number
#Repeatedly asks the user for their input until they enter a number (Integer or FLoat)
while True:
    try:
        x = float(input("What is your first number?\n: "))
        break
    except ValueError:
        print("Please enter a valid number.")


while True:
    try:
        y = float(input("What is your first number?\n: "))
        break
    except ValueError:
        print("Please enter a valid number.")


#Asks the user what operation they want to perform
#Repeatedly asks the user for what operation they want until they enter a integer in the range of 1 - 4
while True:
    decision = input("What operation would you like to perform?\n1 = Addition\n2 = Subtraction\n3 = Multiplication\n4 = Division\n: ")

    if not decision.isdigit():
        print("Invalid input. Please enter a number.\n: ")
        continue

    decision = int(decision)

    if decision not in range(1, 5):
        print("Out of range. Please enter a number between 1 and 4.\n: ")
    else:
        break

#Performs the operation the user selected
if decision == 1:
    print(add(x, y))
if decision == 2:
    print(subtract(x, y))
if decision == 3:
    print(multiply(x, y))
if decision == 4:
    print(divide(x, y))

