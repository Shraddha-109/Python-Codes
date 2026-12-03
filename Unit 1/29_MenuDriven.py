while True: 
    print("\n----- MATHEMATICAL MENU -----") 
    print("1. Check Prime") 
    print("2. Check Palindrome") 
    print("3. Check Armstrong") 
    print("4. Find Factorial") 
    print("5. Fibonacci Series") 
    print("6. Exit") 

    choice = int(input("Enter your choice: ")) 

    if choice == 1: 
        num = int(input("Enter number: ")) 
        prime = True 
        if num <= 1: 
            prime = False 
        else: 
            for i in range(2, num): 
                if num % i == 0: 
                    prime = False 
                    break 
        if prime: 
            print("Prime number") 
        else: 
            print("Not a prime number") 

    elif choice == 2: 
        num = int(input("Enter number: ")) 
        original = num 
        temp = abs(num) 
        reverse = 0 
        while temp > 0: 
            digit = temp % 10 
            reverse = reverse * 10 + digit 
            temp = temp // 10 
        if num >= 0 and original == reverse: 
            print("Palindrome number") 
        else: 
            print("Not a palindrome number") 

  
    elif choice == 3: 
        num = int(input("Enter number: ")) 
        if num < 0: 
            print("Not an Armstrong number") 
        else: 
            temp = num 
            power = len(str(num)) 
            total = 0 
            while temp > 0: 
                digit = temp % 10 
                total = total + digit ** power 
                temp = temp // 10 
            if total == num: 
                print("Armstrong number") 
            else: 
                print("Not an Armstrong number") 

    elif choice == 4: 
        num = int(input("Enter a non-negative number: ")) 
        if num < 0: 
            print("Factorial is not defined for negative numbers") 
        else: 
            fact = 1 
            for i in range(1, num + 1): 
                fact = fact * i 
            print("Factorial =", fact) 

    elif choice == 5: 
        n = int(input("Enter number of terms: ")) 
        a = 0 
        b = 1 
        if n <= 0: 
            print("Enter a positive number of terms") 
        else: 
            for i in range(n): 
                print(a, end=" ") 
                a, b = b, a + b 
            print() 

    elif choice == 6: 
        print("Thank you!") 
        break 

    else: 
        print("Invalid choice. Please try again.") 

 