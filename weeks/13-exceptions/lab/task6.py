tries = 0
number = None
while number is None:
    tries = tries + 1
    try:
        number = int(input("Number: "))
    except ValueError:
        number = None
print("Number:", number)
print("Tries:", tries)
