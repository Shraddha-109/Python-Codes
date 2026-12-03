# Different types of exception handling

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Division:", a / b)

    values = [10, 20, 30]
    index = int(input("Enter list index (0 to 2): "))
    print("List value:", values[index])

    age = int(input("Enter your age: "))
    if age < 18:
        raise ValueError("Age must be 18 or above")

except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError as e:
    print("Invalid value:", e)
except IndexError:
    print("Invalid list index")
else:
    print("No exception occurred")
finally:
    print("Program completed")
