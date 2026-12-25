try:
    with open("notes.txt") as file:
        lines = file.readlines()
    print("Notes:", len(lines))
except FileNotFoundError:
    print("No notes yet")
