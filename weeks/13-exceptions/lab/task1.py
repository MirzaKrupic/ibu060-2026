text = input("Number: ")
try:
    number = int(text)
    print("Double:", number * 2)
except ValueError:
    print("Not a number")
