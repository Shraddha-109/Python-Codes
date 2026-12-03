# Student marks using *args and **kwargs

def student_result(name, *marks, **details):
    total = sum(marks)
    average = total / len(marks) if marks else 0
    highest = max(marks) if marks else 0

    print("\nStudent Name:", name)
    for key, value in details.items():
        print(key, ":", value)

    print("Total Marks:", total)
    print("Average Marks:", average)
    print("Highest Marks:", highest)

    return total, average, highest

student_result("Aarav", 78, 85, 90, roll_no=12, student_class="MCA")
