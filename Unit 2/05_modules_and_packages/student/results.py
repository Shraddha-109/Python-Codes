def show_result(marks):
    total = sum(marks)
    average = total / len(marks) if marks else 0
    print("Total Marks:", total)
    print("Average Marks:", average)
