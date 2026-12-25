count = 0
with open("poem.txt") as source:
    with open("poem_upper.txt", "w") as target:
        for line in source:
            target.write(line.upper())
            count = count + 1
print("Lines:", count)
