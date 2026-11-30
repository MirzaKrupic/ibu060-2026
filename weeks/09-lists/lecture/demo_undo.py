words = []
command = input("> ")
while command != "quit":
    parts = command.split()
    if parts[0] == "add":
        words.append(parts[1])
    elif parts[0] == "undo":
        if len(words) > 0:
            words.pop()
        else:
            print("Nothing to undo")
    elif parts[0] == "show":
        print(" ".join(words))
    command = input("> ")
