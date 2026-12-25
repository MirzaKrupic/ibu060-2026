try:
    slices = int(input("Slices: "))
    people = int(input("People: "))
    print(slices // people)
except ValueError:
    print("Type numbers")
except ZeroDivisionError:
    print("Nobody to share with")
