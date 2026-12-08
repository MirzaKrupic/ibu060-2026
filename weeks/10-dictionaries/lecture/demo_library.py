borrowed = {}

command = input("> ")
while command != "quit":
    parts = command.split()
    if parts[0] == "borrow":
        if parts[1] in borrowed:
            print("Already borrowed by", borrowed[parts[1]])
        else:
            borrowed[parts[1]] = parts[2]
    elif parts[0] == "return":
        if parts[1] in borrowed:
            del borrowed[parts[1]]
        else:
            print("Not borrowed")
    elif parts[0] == "who":
        print(borrowed.get(parts[1], "On the shelf"))
    command = input("> ")

print("Books out:", len(borrowed))
