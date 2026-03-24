try:
    f=open("data.txt","r")
    content = f.read()
except FileNotFoundError:
    print("error: File not found")
finally:
    try:
        f.close()
        print("file closed successfully")
    except:
        print("file was not opened")