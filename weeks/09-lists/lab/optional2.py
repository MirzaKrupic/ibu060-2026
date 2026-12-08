numbers = []
for i in range(5):
    numbers.append(int(input("Number: ")))
ordered = sorted(numbers)
print("Second:", ordered[-2])
