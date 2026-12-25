with open("trip.txt", "w") as f:
    f.write("Sarajevo\n")

with open("trip.txt") as f:
    print(f.read())
