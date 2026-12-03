number = int(input("Enter a positive integer: ")) 
if number < 0: 
    print("Not an Armstrong number") 
else: 
    temp = number 
    digits = len(str(number)) 
    total = 0 

    while temp > 0: 
        digit = temp % 10 
        total = total + digit ** digits 
        temp = temp // 10 

    if total == number: 
        print("Armstrong number") 
    else: 
        print("Not an Armstrong number") 