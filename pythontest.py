def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    try:
        if b == 0:
            raise ZeroDivisionError
        return a / b
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
print("Welcome to the Function Calculator!")
print("Please enter a mathematical expression to evaluate:")
operation= input("Please enter an operation, such as addition (+), subtraction (-), multiplication (*), or division (/): ")
running=True
while running==True:
    if operation == "+":
        a=float(input("Enter a number to add: "))
        b=float(input("Enter another number to add:"))
        result=add(a, b)
        print("The result is ", result)
        cont=input("Do you want to continue? (yes/no): ")
        if cont == "no":
            running=False
        elif cont == "yes":
            operation= input("Please enter an operation, such as addition (+), subtraction (-), multiplication (*), or division (/): ")
            continue
        else:
            print("Please enter a valid response.")
            cont=input("Do you want to continue? (yes/no): ")
            operation= input("Please enter an operation, such as addition (+), subtraction (-), multiplication (*), or division (/): ")
    elif operation == "-":
        a=float(input("Enter a number to subtract: "))
        b=float(input("Enter another number to subtract: "))
        result=subtract(a,b)
        print("The result is", result)
        cont=input("Do you want to continue? (yes/no): ")
        if cont == "no":
            running=False
        elif cont == "yes":
            operation= input("Please enter an operation, such as addition (+), subtraction (-), multiplication (*), or division (/): ")
            continue
        else:
            print("Please enter a valid response.")
            cont=input("Do you want to continue? (yes/no): ")
            operation= input("Please enter an operation, such as addition (+), subtraction (-), multiplication (*), or division (/): ")
    elif operation == "*":
        a=float(input("Enter a number to multiply:"))
        b=float(input("Enter another number to multiply:"))
        result=multiply(a,b)
        print("The result is", result)
        cont=input("Do you want to continue? (yes/no): ")
        if cont == "no":
            running=False
        elif cont == "yes":
            operation= input("Please enter an operation, such as addition (+), subtraction (-), multiplication (*), or division (/): ")
            continue
        else:
            print("Please enter a valid response.")
            cont=input("Do you want to continue? (yes/no): ")
            operation= input("Please enter an operation, such as addition (+), subtraction (-), multiplication (*), or division (/): ")
    elif operation == "/":
        a=float(input("Enter a number to divide:"))
        b=float(input("Enter what number to divide by:"))
        result=divide(a,b)
        print("The result is", result)  
    else:
        print("Please enter a valid operation.")



