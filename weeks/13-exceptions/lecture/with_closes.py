try:
    with open("budget.txt") as f:
        for line in f:
            print(int(line) * 2)
except ValueError:
    print("Bad line, file closed")
