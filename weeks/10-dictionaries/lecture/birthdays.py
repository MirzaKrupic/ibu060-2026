birthdays = {}

for i in range(3):
    name = input("Name: ")
    month = int(input("Month: "))
    birthdays[name] = month

who = input("Who? ")
print(who, "was born in month", birthdays.get(who, "unknown"))
