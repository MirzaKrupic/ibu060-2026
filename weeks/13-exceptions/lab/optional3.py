total = 0
count = 0
skipped = 0
try:
    with open("readings.txt") as file:
        for line in file:
            try:
                total = total + int(line)
                count = count + 1
            except ValueError:
                skipped = skipped + 1
    print("Average:", total // count)
    print("Skipped:", skipped)
except FileNotFoundError:
    print("No file")
except ZeroDivisionError:
    print("No numbers")
