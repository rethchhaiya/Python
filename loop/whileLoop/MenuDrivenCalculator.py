
def add(a, b):
    return a + b

def substract(a, b):
    return a - b

def multifly(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b 
    else:
        print("Can not divided by zero")

def printResult(result):
    print("Result: ", result)

while True:
    print()
    print("1. Addition") 
    print("2. Subtraction")
    print("3. Multiplication") 
    print("4. Division") 
    print("5. Exit")
    choice = input("Enter your choice: ")
    print()

    if choice == "5":
        print("Exit program")
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter seconds number: "))

    if choice == "1":
        printResult(add(num1, num2))
    elif choice == "2":
        printResult(substract(num1, num2))
    elif choice == "3":
        printResult(multifly(num1, num2))
    elif choice == "4":
        printResult(divide(num1, num2))
