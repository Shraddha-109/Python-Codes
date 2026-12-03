number = int(input("Enter a number: "))

reverse = 0
temp = number

while temp != 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = int(temp / 10)

print("Reversed number =", reverse)



#for loop-
'''number = int(input("Enter a number: "))

temp = number
reverse = 0

if temp < 0:
    temp = -temp

for i in range(len(str(temp))):
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

if number < 0:
    reverse = -reverse

print("Reversed number =", reverse)'''