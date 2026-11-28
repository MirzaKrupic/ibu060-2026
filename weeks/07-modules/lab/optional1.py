import random

length = int(input("Length: "))
password = ""
for _ in range(length):
    password += str(random.randint(0, 9))
print("Password:", password)
