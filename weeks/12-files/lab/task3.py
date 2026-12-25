number = int(input("Number: "))
count = int(input("Count: "))
with open("multiples.txt", "w") as file:
    for step in range(1, count + 1):
        file.write(str(number * step) + "\n")
print("Written:", count)
