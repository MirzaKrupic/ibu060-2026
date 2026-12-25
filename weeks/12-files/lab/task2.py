with open("students.txt") as file:
    lines = file.readlines()
print("Students:", len(lines))
print("Last:", lines[-1].strip())
