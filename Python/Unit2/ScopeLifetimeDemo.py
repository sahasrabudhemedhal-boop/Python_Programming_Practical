# Global variable
x = 10

def display():
    # Local variable
    y = 20
    print("Global variable x =", x)
    print("Local variable y =", y)

def change():
    global x  #global is a keyword used to declare a variable not to assign a value 
    x = 100
    print("Modified global variable x =", x)

# Calling functions
print("Before function call:")
display()
print("After function call:")
change()


#n is the argument 
# Lambda functions
square = lambda n: n * n
print("Square of 5 =", square(5))

cube = lambda n: n * n * n
print("Cube of 3 =", cube(3))

maximum = lambda a, b: a if a > b else b
print("Maximum of 10 and 20 =", maximum(10, 20))

addition = lambda a, b: a + b
print("Addition of 10 and 20 =", addition(10, 20))
