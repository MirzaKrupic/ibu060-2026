try:
    first = int(input("First: "))
    second = int(input("Second: "))
    operation = input("Operation: ")
    if operation == "add":
        result = first + second
    elif operation == "subtract":
        result = first - second
    elif operation == "multiply":
        result = first * second
    elif operation == "divide":
        result = first // second
    else:
        raise ValueError("Unknown operation")
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError as error:
    print("Problem:", error)
else:
    print("Result:", result)
finally:
    print("Done")
