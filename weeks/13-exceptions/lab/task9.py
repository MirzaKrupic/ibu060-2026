def check_age(age):
    if age < 0 or age > 120:
        raise ValueError("Age must be from 0 to 120")
    return age


try:
    age = check_age(int(input("Age: ")))
    print("Accepted:", age)
except ValueError as error:
    print("Problem:", error)
