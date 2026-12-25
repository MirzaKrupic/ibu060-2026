try:
    first = int(input("First: "))
    second = int(input("Second: "))
    print("Result:", first // second)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Numbers only")
