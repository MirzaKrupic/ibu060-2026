def has_digit(number, digit):
    if number == 0:
        return False
    if number % 10 == digit:
        return True
    return has_digit(number // 10, digit)


number = int(input("Number: "))
digit = int(input("Digit: "))
if has_digit(number, digit):
    print(number, "has the digit", digit)
else:
    print(number, "does not have the digit", digit)
