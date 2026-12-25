with open("tones.bin", "wb") as f:
    f.write(bytes([10, 20, 30]))

with open("tones.bin", "rb") as f:
    data = f.read()
print(list(data))
