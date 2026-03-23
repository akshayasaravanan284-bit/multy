a =int(input("enter first number: "))
b =int(input("enter second number: "))
c =int(input("enter third number: "))
d =int(input("enter fourth number: "))
min1 = a if a> b else b
minimum= a if min1 > c else c
min2 = c if c> d else c
minimum= c if min1 > d else d
print("minimum number is: ", minimum)