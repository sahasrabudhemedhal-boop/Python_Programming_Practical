#these are the positional arguments 
def addition(a,b):
    return a+b

def subtraction(a,b):
    return a-b

def multiplication(a,b):
    return a*b

def division(a,b):
    if b==0:
        return "Error:Division by zero"

    return a/b

print("Addition:",addition(5,3))
print("Subtraction:",subtraction(5,3))
print("Multiplication:",multiplication(5,3))
print("Division:",division(5,0))

addition(a=5,b=3)
subtraction(a=5,b=3)
multiplication(a=5,b=3)
division(a=5,b=0)

