def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b == 0:
        return "cannot be divided by zero"
    else:
        return a/b
def mod(a,b):
    if b == 0:
        return "cannot be divided by zero"
    else:
        return a%b
def power(a,b):
    return a**b

while True:
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Modulus")
    print("6.Power")
    print("7.Exit")

    choice = int(input("Enter your choice: "))

    if choice == 7:
        print("Calculator is closed")
        break

    if choice < 1 or choice > 7:
        print("Invalid input")
        continue

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == 1:
        print("Result :", add(num1, num2))
    elif choice == 2:
        print("Result :", sub(num1, num2))
    elif choice == 3:
        print("Result :", mul(num1, num2))
    elif choice == 4:
        print("Result :", div(num1, num2))
    elif choice == 5:
        print("Result :", mod(num1, num2))
    elif choice == 6:
        print("Result :", power(num1, num2))
