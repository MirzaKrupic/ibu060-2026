with open("stock.txt") as f:
    for line in f:
        parts = line.split()
        print(parts[0], int(parts[1]) * 2)
