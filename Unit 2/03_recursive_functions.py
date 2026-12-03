# Factorial and Fibonacci using recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

number = int(input("Enter a number for factorial: "))
if number < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial =", factorial(number))

terms = int(input("Enter number of Fibonacci terms: "))
print("Fibonacci series:")
for i in range(terms):
    print(fibonacci(i), end=" ")
print()
