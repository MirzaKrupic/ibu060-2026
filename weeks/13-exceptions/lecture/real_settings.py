settings = {"volume": 50, "theme": "light"}
try:
    with open("settings.txt") as f:
        for line in f:
            try:
                key, value = line.strip().split("=")
                if key == "volume":
                    volume = int(value)
                    if 0 <= volume <= 100:
                        settings["volume"] = volume
                elif key == "theme":
                    settings["theme"] = value
            except ValueError:
                print("Skipped:", line.strip())
except FileNotFoundError:
    print("No settings file, using defaults")
print("Volume:", settings["volume"])
print("Theme:", settings["theme"])
