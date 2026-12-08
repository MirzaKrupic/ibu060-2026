limit = int(input("Limit: "))
prices = []
for item in range(5):
    prices.append(int(input("Price: ")))
count = 0
for p in prices:
    if p > limit:
        count = count + 1
print("Expensive:", count)
