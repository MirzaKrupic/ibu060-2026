discounts = {"SAVE10": 10, "SAVE20": 20, "HALF": 50}

price = int(input("Price: "))
code = input("Code: ")
if code in discounts:
    print("Final price:", price - price * discounts[code] // 100)
else:
    print("Invalid code")
