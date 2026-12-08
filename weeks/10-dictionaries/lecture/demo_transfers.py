accounts = {"Ana": 100, "Eli": 50, "Mia": 20}

line = input("Transfer: ")
while line != "end":
    parts = line.split()
    sender = parts[0]
    receiver = parts[1]
    amount = int(parts[2])
    if sender not in accounts or receiver not in accounts:
        print("Unknown account")
    elif accounts[sender] < amount:
        print("Not enough money")
    else:
        accounts[sender] = accounts[sender] - amount
        accounts[receiver] = accounts[receiver] + amount
    line = input("Transfer: ")

for name in accounts:
    print(name, accounts[name])
