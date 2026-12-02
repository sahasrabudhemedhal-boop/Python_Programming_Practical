
# Create an employee dictionary 
#when we store multiple items we use nested dictioanry 
employee = {
    101: {"name": "Rahul", "department": "IT", "salary": 30000},
    102: {"name": "Priya", "department": "HR", "salary": 25000},
    103: {"name": "Amit", "department": "Sales", "salary": 40000}
}

print("Employee Details:")
print(employee)

# Add a new employee
employee[104] = {"name": "Sneha", "department": "Finance", "salary": 35000}
print("\nAfter Adding:", employee)

# Update employee salary
employee[101]["salary"] = 45000
print("\nAfter Updating Salary:", employee)

# Delete an employee
del employee[103]
print("\nAfter Deleting Employee:", employee)

# Display keys, values and key-value pairs
print("\nEmployee IDs:", employee.keys())
print("Employee Details:", employee.values())
print("Key-Value Pairs:", employee.items())

# Search employee using employee ID
emp_id = int(input("\nEnter Employee ID to search: "))

if emp_id in employee:
    print("Employee Found:", employee[emp_id])
else:
    print("Employee Not Found")

# Dictionary comprehension
salary_limit = int(input("\nEnter salary limit: "))

high_salary = {
    emp_id: details
    for emp_id, details in employee.items()
    if details["salary"] > salary_limit
}

print("Employees earning above", salary_limit, ":", high_salary)
