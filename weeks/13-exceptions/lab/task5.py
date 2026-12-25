total = 0
skipped = 0
with open("scores.txt") as file:
    for line in file:
        try:
            total = total + int(line)
        except ValueError:
            skipped = skipped + 1
print("Total:", total)
print("Skipped:", skipped)
