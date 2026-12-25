longest = ""
with open("poem.txt") as file:
    for line in file:
        line = line.strip()
        if len(line) > len(longest):
            longest = line
print("Longest:", longest)
