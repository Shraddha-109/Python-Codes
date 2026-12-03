number = int(input("Enter a number: "))

total = 0
product = 1

if number < 0:
    number = -number

while number > 0:
    digit = number % 10
    total += digit
    product *= digit
    number //= 10

print("Sum of digits =", total)
print("Product of digits =", product)
 