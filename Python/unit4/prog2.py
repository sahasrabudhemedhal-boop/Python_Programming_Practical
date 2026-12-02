# Create and open file in write mode
f = open("student.txt", "w")

# Accept student details
n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")

    f.write("Name: " + name + "\n")
    f.write("Roll No: " + roll + "\n")
    f.write("Marks: " + marks + "\n")

f.close()

# Read and display complete file
f = open("student.txt", "r")

print("\nStudent Details:")
print(f.read())

f.close()

# Append additional student records
f = open("student.txt", "a")

name = input("\nEnter new student name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")

f.write("Name: " + name + "\n")
f.write("Roll No: " + roll + "\n")
f.write("Marks: " + marks + "\n")

f.close()

# Read file line by line
f = open("student.txt", "r")

print("\nUpdated Student Records:")

for line in f:
    print(line, end="")

f.close()