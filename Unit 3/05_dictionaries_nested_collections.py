# Employee information using dictionary

employee = {
    "employee_id": 101,
    "name": "Riya",
    "department": "IT",
    "salary": 35000
}

print("Employee:", employee)

employee["city"] = "Pune"          # Add
employee["salary"] = 40000        # Update
print("After adding and updating:", employee)

print("Keys:", employee.keys())
print("Values:", employee.values())
print("Items:", employee.items())

search_id = int(input("Enter employee ID to search: "))
if search_id == employee["employee_id"]:
    print("Employee found:", employee)
else:
    print("Employee not found")

del employee["city"]              # Delete
print("After deleting city:", employee)

employees = {
    101: {"name": "Riya", "salary": 40000},
    102: {"name": "Aman", "salary": 25000},
    103: {"name": "Neha", "salary": 50000}
}

limit = int(input("Enter salary limit: "))
high_salary = {
    emp_id: details for emp_id, details in employees.items()
    if details["salary"] > limit
}
print("Employees earning above limit:", high_salary)
