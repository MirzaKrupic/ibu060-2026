total = 0
biggest = 0
with open("expenses.txt") as file:
    for line in file:
        amount = int(line)
        total = total + amount
        if amount > biggest:
            biggest = amount
print("Total:", total)
print("Biggest:", biggest)
