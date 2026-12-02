
# 1. Division by Zero and Invalid Numerical Input

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b
    print("Division:", result)

except ZeroDivisionError:
    print("Cannot divide by zero!")

except ValueError:
    print("Please enter valid numbers!")

else:
    print("Division completed successfully.")

finally:
    print("Division operation completed.")


# 2. Handling Invalid List Index

try:
    numbers = [10, 20, 30, 40]

    index = int(input("\nEnter list index (0-3): "))

    print("Element:", numbers[index])

except IndexError:
    print("Invalid list index!")

except ValueError:
    print("Please enter a valid integer!")


# 3. Using raise to Check Age
# raise already generates exception with a message 
try:
    age = int(input("\nEnter your age: "))

    if age < 18:
        raise ValueError("Age must be 18 or above!")

except ValueError:
    print("Invalid age! You must be 18 or above.")

else:
    print("You are eligible.")
