# Arithmetic operations using user-defined functions

def add(a, b, operation="addition"):
    return a + b

def subtract(a, b, operation="subtraction"):
    return a - b

def multiply(a, b, operation="multiplication"):
    return a * b

def divide(a, b, operation="division"):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

print("Addition:", add(x, b=y))
print("Subtraction:", subtract(a=x, b=y))
print("Multiplication:", multiply(x, y))
print("Division:", divide(x, y))
