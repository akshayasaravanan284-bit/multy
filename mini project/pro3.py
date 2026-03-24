try:
    a=int(input("enter a first number:"))
    b=int(input("enter a second number:"))
    print("Choose operations: +, -,*,/")
    op=input("enter operator:")
    if op == "+":
        print("Result:", a+b)
    elif op == "-":
        print("Result:", a-b)
    elif op == "*":
        print("Result:", a*b)
    elif op =="/":
        print("Result:", a/b)
    else: 
        print("invalid operator")
except ZeroDivisionError:
      print("Error: Cannot divide by zero")
except ValueError:
    print("error:,Invalid input")
else:
    print("calculation successful")


    