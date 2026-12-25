total = 0
rejected = []
try:
    with open("orders.txt") as f:
        for line in f:
            parts = line.strip().split(",")
            try:
                total += int(parts[1]) * int(parts[2])
            except (ValueError, IndexError):
                rejected.append(line.strip())
    with open("rejected.txt", "w") as out:
        for line in rejected:
            out.write(line + "\n")
    print("Total:", total)
    print("Rejected lines:", len(rejected))
except FileNotFoundError:
    print("orders.txt not found")
