# Run from terminal, for example:
# python 05_command_line_arguments.py 10 + 5

import sys

if len(sys.argv) != 4:
    print("Usage: python 05_command_line_arguments.py number1 operator number2")
else:
    a = float(sys.argv[1])
    operator = sys.argv[2]
    b = float(sys.argv[3])

    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "*":
        result = a * b
    elif operator == "/":
        if b == 0:
            result = "Cannot divide by zero"
        else:
            result = a / b
    else:
        result = "Invalid operator"

    print("Result:", result)
