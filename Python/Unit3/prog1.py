
# Accept a sentence from the user
s = input("Enter a sentence: ")

print("\nLength of string:", len(s))

print("Uppercase:", s.upper())

print("Lowercase:", s.lower())

print("After removing spaces:", s.strip())

# Replace a word
old = input("\nEnter word to replace: ")
new = input("Enter new word: ")
print("After replacement:", s.replace(old, new))

# Count a character
ch = input("Enter a character to count: ")
print("Occurrences:", s.count(ch))

# Check starting and ending substring
start = input("Enter starting substring: ")
end = input("Enter ending substring: ")

print("Starts with:", s.startswith(start))
print("Ends with:", s.endswith(end))

# String concatenation
s2 = input("\nEnter another string: ")
print("Concatenation:", s + " " + s2)

# String repetition
print("Repetition:", s * 2)

# Membership operators ->in and not in
word = input("Enter word to search: ")
print("Word present:", word in s)
