errors = 0
with open("server.log") as f:
    for line in f:
        if "ERROR" in line:
            errors = errors + 1

print("Errors:", errors)
