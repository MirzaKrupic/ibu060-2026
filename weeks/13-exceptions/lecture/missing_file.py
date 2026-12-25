try:
    with open("menu.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("No menu today")
