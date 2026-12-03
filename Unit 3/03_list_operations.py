# List operations and list comprehension

n = int(input("How many numbers? "))
numbers = []

for i in range(n):
    value = int(input("Enter number: "))
    numbers.append(value)

print("Original list:", numbers)

position = int(input("Enter position to insert (starting from 0): "))
value = int(input("Enter value to insert: "))
numbers.insert(position, value)
print("After insert:", numbers)

value = int(input("Enter a value to remove: "))
if value in numbers:
    numbers.remove(value)
else:
    print("Value not found")

print("Ascending:", sorted(numbers))
print("Descending:", sorted(numbers, reverse=True))
print("Maximum:", max(numbers) if numbers else "No values")
print("Minimum:", min(numbers) if numbers else "No values")
print("Sum:", sum(numbers))

print("Concatenation:", numbers + [100, 200])
print("Repetition:", numbers * 2)
if numbers:
    print("First element:", numbers[0])
print("Is 10 present?", 10 in numbers)

even = [x for x in numbers if x % 2 == 0]
odd = [x for x in numbers if x % 2 != 0]
squares = [x * x for x in numbers]
print("Even numbers:", even)
print("Odd numbers:", odd)
print("Squares:", squares)

numbers.append(50)
numbers.extend([60, 70])
if numbers:
    numbers.pop()
numbers.sort()
numbers.reverse()
print("List after methods:", numbers)
