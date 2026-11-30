balance = int(input("Start: "))
line = input("Transactions: ")

balances = []
for t in line.split():
    balance = balance + int(t)
    balances.append(balance)

print(balances)
print("Lowest:", min(balances))
first = -1
for i in range(len(balances)):
    if balances[i] < 0 and first == -1:
        first = i + 1
if first == -1:
    print("Never below zero")
else:
    print("Below zero after transaction", first)
