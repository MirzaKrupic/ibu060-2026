total = 0
with open("receipt.txt") as f:
    for line in f:
        name, price = line.strip().split(",")
        total = total + float(price)
        print(name, price)
print("Total:", round(total, 2))
