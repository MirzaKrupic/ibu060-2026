entry = input("Entry: ")
with open("journal.txt", "a") as file:
    file.write(entry + "\n")
with open("journal.txt") as file:
    lines = file.readlines()
print("Entries:", len(lines))
