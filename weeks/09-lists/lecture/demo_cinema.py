hall = []
for r in range(3):
    hall.append(["."] * 5)

seat = input("Seat: ")
while seat != "done":
    parts = seat.split()
    row = int(parts[0]) - 1
    col = int(parts[1]) - 1
    if hall[row][col] == "X":
        print("Taken")
    else:
        hall[row][col] = "X"
    seat = input("Seat: ")

free = 0
for row in hall:
    print(" ".join(row))
    free = free + row.count(".")
print("Free seats:", free)
