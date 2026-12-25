with open("poem.txt") as file:
    lines = file.readlines()
lines.reverse()
with open("reversed.txt", "w") as file:
    for line in lines:
        file.write(line)
print("Lines:", len(lines))
