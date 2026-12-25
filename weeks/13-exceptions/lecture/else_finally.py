try:
    n = int(input("Number: "))
except ValueError:
    print("Not a number")
else:
    print("Double:", n * 2)
finally:
    print("Bye")
