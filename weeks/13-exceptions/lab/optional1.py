lines = None
while lines is None:
    name = input("File: ")
    try:
        with open(name) as file:
            lines = file.readlines()
    except FileNotFoundError:
        lines = None
print("Lines:", len(lines))
