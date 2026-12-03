maths = float(input("Enter Mathematics marks: ")) 
physics = float(input("Enter Physics marks: ")) 
chemistry = float(input("Enter Chemistry marks: ")) 

total = maths + physics + chemistry 
percentage = total / 300 * 100  

if maths >= 60 and physics >= 60 and chemistry >= 60 and percentage >= 45: 
    print("Eligible for admission") 
else: 
    print("Not eligible for admission") 

print("Overall percentage =", percentage) 