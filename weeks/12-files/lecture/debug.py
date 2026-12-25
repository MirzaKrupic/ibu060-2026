# each part has a bug: find it and fix it
with open("diary.txt", "w") as f:
    f.write("wed\n")

total = 0
with open("nums.txt") as f:
    for line in f:
        total = total + line
print(total)
