number = int(input("Enter a number: "))

original = number
reverse = 0

if number >= 0:
    while number > 0:
        digit = number % 10
        reverse = reverse * 10 + digit
        number = number // 10

if original == reverse:
    print("Palindrome number")
else:
    print("Not a palindrome number")



'''
number = int(input("Enter a number: "))

original = number
reverse = 0

if number >= 0:
    for i in range(len(str(number))):
        digit = number % 10
        reverse = reverse * 10 + digit
        number = number // 10

if original == reverse:
    print("Palindrome number")
else:
    print("Not a palindrome number")
'''