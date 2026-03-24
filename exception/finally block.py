try:
    print(10/0)
except ZeroDivisionError:
    print("Error occurred")
finally:
    print("Execution successful")