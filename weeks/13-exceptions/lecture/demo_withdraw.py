def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise ValueError("Not enough money")
    return balance - amount


try:
    amount = int(input("Amount: "))
    print("Balance:", withdraw(100, amount))
except ValueError as error:
    print("Error:", error)
