balance = 500
while True:
    command = input("Command: ")
    if command == "quit":
        break
    try:
        action, amount = command.split()
        amount = int(amount)
    except ValueError:
        print("Use: deposit 100 or withdraw 50")
        continue
    try:
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if action == "deposit":
            balance += amount
        elif action == "withdraw":
            if amount > balance:
                raise ValueError("Not enough money")
            balance -= amount
        else:
            raise ValueError("Unknown command")
        print("Balance:", balance)
    except ValueError as error:
        print("Error:", error)
