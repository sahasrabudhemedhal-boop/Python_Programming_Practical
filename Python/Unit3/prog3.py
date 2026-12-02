# Create a list of n numbers
n = int(input("Enter how many numbers: "))

numbers = []

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

print("Original List:", numbers)

# Insert an element at a specified position
value = int(input("Enter number to insert: "))
position = int(input("Enter position to insert: "))
numbers.insert(position, value)
print("After Insert:", numbers)

# Remove an element
value = int(input("Enter number to remove: "))
if value in numbers:
    numbers.remove(value)
    print("After Remove:", numbers)
else:
    print("Element not found")

# Sorting
numbers.sort()
print("Ascending Order:", numbers)

numbers.sort(reverse=True)
print("Descending Order:", numbers)

# Maximum, minimum and sum
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))

# List concatenation
list2 = [100, 200]
print("Concatenation:", numbers + list2)

# List repetition
print("Repetition:", numbers * 2)

# Indexing
print("First Element:", numbers[0])

# Membership
check = int(input("Enter number to search: "))
print("Is number present?", check in numbers)

# List comprehension
even = [x for x in numbers if x % 2 == 0]
odd = [x for x in numbers if x % 2 != 0]
squares = [x * x for x in numbers]

print("Even Numbers:", even)
print("Odd Numbers:", odd)
print("Squares:", squares)

# Demonstrating list methods
numbers.append(50)
print("After Append:", numbers)

numbers.extend([60, 70])
print("After Extend:", numbers)

numbers.insert(0, 10)
print("After Insert:", numbers)

if 10 in numbers:
    numbers.remove(10)
print("After Remove:", numbers)

numbers.pop()
print("After Pop:", numbers)

numbers.sort()
print("After Sort:", numbers)

numbers.reverse()
print("After Reverse:", numbers)
