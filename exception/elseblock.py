try:
    num=int(input("enter number: "))
    print(2/num)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("invalid input")
else:
    print(" no error occured")
