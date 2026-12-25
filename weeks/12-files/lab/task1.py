note = input("Note: ")
with open("note.txt", "w") as file:
    file.write(note + "\n")
with open("note.txt") as file:
    text = file.read()
print("Saved:", text.strip())
