with open("source.txt") as src:
    with open("target.txt", "w") as dst:
        for line in src:
            line = line.strip()
            if line != "":
                dst.write(line + "\n")
