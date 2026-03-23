a =int(input("enter first number: "))
b =int(input("enter second number: "))
c =int(input("enter third number: "))
max1 = a if a> b else b
maximum= a if max1 > c else c
print("maximum number is: ", maximum)