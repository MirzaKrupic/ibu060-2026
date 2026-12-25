try:
    age = int(input("Age: "))
    print("Next year:", age + 1)
except ValueError:
    print("Type a number")
