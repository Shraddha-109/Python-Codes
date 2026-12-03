usage = float(input("Enter monthly data usage in GB: ")) 

if usage < 0: 
    print("Invalid data usage") 
elif usage <= 2: 
    bill = 100 
    print("Mobile data bill = Rs.", bill) 
elif usage <= 5: 
    bill = 100 + (usage - 2) * 50 
    print("Mobile data bill = Rs.", bill) 
else: 
    bill = 100 + (3 * 50) + (usage - 5) * 30 
    print("Mobile data bill = Rs.", bill) 