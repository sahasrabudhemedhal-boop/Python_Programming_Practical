#our function only calculates total, average and highest marks of a student. It takes variable length arguments for marks and keyword arguments for additional information like roll number and class name.
def student_result(name, *marks, **info):
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)

    return total, average, highest


name = input("Enter student name: ")
m1 = int(input("Enter marks of subject 1: "))
m2 = int(input("Enter marks of subject 2: "))
m3 = int(input("Enter marks of subject 3: "))
roll = input("Enter roll number: ")
class_name = input("Enter class: ")

total, average, highest = student_result(name, m1, m2, m3, roll=roll, class_name=class_name)

print("\n----- Student Result -----")
print("Name:", name)
print("Roll Number:", roll)
print("Class:", class_name)
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Highest Marks:", highest)
