number = int(input("Enter a positive integer: ")) 
count = 0 

if number <= 0: 
    print("Enter a positive integer") 
else: 
    print("Factors are:") 
    for i in range(1, number + 1): 
        if number % i == 0: 
            print(i) 
            count = count + 1 
    print("Total number of factors =", count) 

 