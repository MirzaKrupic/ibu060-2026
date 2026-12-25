settings = {}
with open("settings.txt") as f:
    for line in f:
        key, value = line.strip().split("=")
        settings[key] = value

print(settings)
print(settings["theme"])
print(int(settings["fontsize"]) + 2)
