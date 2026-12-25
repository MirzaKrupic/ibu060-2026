def check_age(age):
    if age < 0:
        raise ValueError("Negative age")
    return age


try:
    check_age(-5)
except ValueError as error:
    print("Problem:", error)
