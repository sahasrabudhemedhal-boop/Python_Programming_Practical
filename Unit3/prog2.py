
name = input("Enter full name: ")
email = input("Enter email: ")
mobile = input("Enter mobile number: ")

print("\n----- Student Information -----")

#extract First name and last name
words = name.split()
print("First Name:", words[0])
print("Last Name:", words[-1])

# Reverse name
print("Reversed Name:", name[::-1])

# Username and domain
parts = email.split("@")
print("Username:", parts[0])
print("Domain:", parts[1])

# Last four digits
print("Last four digits:", mobile[-4:])

# Positive and negative indexing
print("First character:", name[0])
print("Last character:", name[-1])

# String formatting
print(f"Student Name: {name}")
print("Email: {}".format(email))
print("Mobile: %s" % mobile)
