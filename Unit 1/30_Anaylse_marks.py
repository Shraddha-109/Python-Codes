n = int(input("Enter number of students: ")) 
if n <= 0: 
    print("Number of students must be positive") 
else: 
    marks_list = [] 
    passed = 0 
    failed = 0 
    above_75 = 0 
    total = 0 

    for i in range(n): 
        marks = float(input("Enter marks of student " + str(i + 1) + " (out of 100): ")) 
        marks_list.append(marks) 
        total = total + marks 

        if marks >= 40: 
            passed = passed + 1 
        else: 
            failed = failed + 1 
        if marks > 75: 
            above_75 = above_75 + 1 

    average = total / n 
    highest = max(marks_list) 
    lowest = min(marks_list) 

    print("Class average =", average) 
    print("Highest marks =", highest) 
    print("Lowest marks =", lowest) 
    print("Number of passed students =", passed) 
    print("Number of failed students =", failed) 
    print("Students scoring above 75% =", above_75) 