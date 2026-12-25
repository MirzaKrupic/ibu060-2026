with open("sensor.bin", "rb") as file:
    data = file.read()
print("Bytes:", len(data))
print("Peak:", max(data))
