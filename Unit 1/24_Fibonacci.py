n = int(input("Enter number of terms: ")) 
a = 0 
b = 1 
total = 0 

if n <= 0: 
    print("Enter a positive number of terms") 
else: 
    print("Fibonacci series:") 
    for i in range(n): 
        print(a, end=" ") 
        total = total + a 
        next_number = a + b 
        a = b 
        b = next_number 

    print() 
    print("Sum of terms =", total) 