try:
    with open("recipe.txt") as f:
        print(f.read())
except FileNotFoundError:
    with open("recipe.txt", "w") as f:
        f.write("Empty recipe\n")
    print("New recipe file created")
