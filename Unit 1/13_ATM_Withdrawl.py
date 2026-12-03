correct_pin = "1234" 
pin = input("Enter your 4-digit PIN: ") 
balance = float(input("Enter account balance: ")) 
amount = float(input("Enter withdrawal amount: ")) 

if pin != correct_pin: 
    print("Incorrect PIN") 
elif amount <= 0: 
    print("Enter a valid withdrawal amount") 
elif amount > balance: 
    print("Insufficient balance") 
else: 
    balance = balance - amount 
    print("Withdrawal successful") 
    print("Remaining balance = Rs.", balance) 