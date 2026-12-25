data = bytes([12, 250, 99, 180, 7, 255, 64])
with open("sensor.bin", "wb") as file:
    file.write(data)
