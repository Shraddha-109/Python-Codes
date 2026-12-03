# Run this file to use the module and package

import arithmetic
from arithmetic import add, subtract
import student

print("Using complete module:")
print("Multiplication:", arithmetic.multiply(4, 5))
print("Division:", arithmetic.divide(10, 2))

print("\nUsing selected functions:")
print("Addition:", add(4, 5))
print("Subtraction:", subtract(9, 3))

print("\nUsing student package:")
student.show_details("Aarav", 12)
student.show_result([80, 75, 90])
