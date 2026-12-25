with open("server.log") as src:
    with open("errors.log", "w") as dst:
        for line in src:
            if "ERROR" in line:
                dst.write(line)
