basket = {}
while True:
    command = input("Command: ")
    if command == "quit":
        break
    parts = command.split()
    try:
        if parts[0] == "add":
            basket[parts[1]] = basket.get(parts[1], 0) + int(parts[2])
        elif parts[0] == "remove":
            del basket[parts[1]]
        elif parts[0] == "show":
            print(basket)
        else:
            print("Unknown command")
    except IndexError:
        print("Command is incomplete")
    except ValueError:
        print("Quantity must be a whole number")
    except KeyError:
        print("Not in the basket")
