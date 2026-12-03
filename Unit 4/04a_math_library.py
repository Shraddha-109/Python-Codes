# Math library

import math

number = float(input("Enter a number: "))

if number >= 0:
    print("Square root:", math.sqrt(number))
else:
    print("Square root is not available for a negative number")

whole = int(abs(number))
print("Factorial of whole-number part:", math.factorial(whole))
print("Power (number raised to 2):", math.pow(number, 2))
print("Ceiling:", math.ceil(number))
print("Floor:", math.floor(number))
