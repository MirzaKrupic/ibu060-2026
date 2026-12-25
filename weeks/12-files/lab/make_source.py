data = bytes(range(10, 100, 9))
with open("source.bin", "wb") as file:
    file.write(data)
