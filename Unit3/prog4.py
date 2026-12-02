# Create a tuple of student roll numbers
roll_numbers = (101, 102, 103, 104, 105)

print("Student Roll Numbers:", roll_numbers)

# Tuple indexing
print("First Roll Number:", roll_numbers[0])

# Tuple slicing
print("First Three Roll Numbers:", roll_numbers[0:3])

# Tuple concatenation
new_roll_numbers = (106, 107)
print("Concatenated Tuple:", roll_numbers + new_roll_numbers)

# Create two sets for different courses
course1 = {101, 102, 103, 104}
course2 = {103, 104, 105, 106}

print("\nCourse 1:", course1)
print("Course 2:", course2)

# Set operations
print("Union:", course1.union(course2))
print("Intersection:", course1.intersection(course2))
print("Difference:", course1.difference(course2))
print("Symmetric Difference:", course1.symmetric_difference(course2))

# Subset and superset
print("Is Course 1 subset of Course 2?", course1.issubset(course2))
print("Is Course 1 superset of Course 2?", course1.issuperset(course2))

# Add and remove elements
course1.add(107)
print("After Adding:", course1)

course1.remove(101)
print("After Removing:", course1)

# Set comprehension
squares = {x * x for x in range(1, 11) if x % 2 == 0}
print("Squares of Even Numbers:", squares)
            