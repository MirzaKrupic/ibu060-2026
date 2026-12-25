total = 0
with open("nums.txt") as f:
    for line in f:
        total = total + int(line)

print(total)
