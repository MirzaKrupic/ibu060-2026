extensions = {"Ana": 101, "Eli": 102, "Mia": 103}

name = input("Name: ")
if name in extensions:
    print("Extension:", extensions[name])
else:
    print("No such person")
