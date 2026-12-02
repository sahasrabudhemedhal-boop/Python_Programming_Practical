import sys 
#It is a module to access command line arguments

#command line arguments are strings, so we need to convert them into float type
#but op is a string so we don't need to convert it into float type

num1=float(sys.argv[1])
num2=float(sys.argv[2])
op=(sys.argv[3])

if op=='+':
    print("addition is:", num1+num2)

elif op=='-':
    print("subtraction is:", num1-num2)

elif op=='*':
    print("multiplication is:", num1*num2)

elif op=='/':
    if num2==0:
        print("division by zero not possible")
    else:
        print("division is:", num1/num2)

else:
    print("invalid operator")
