with open("sample.bin", "rb") as file:
    head = file.read(2)
if head == bytes([80, 75]):
    print("Looks like a zip file")
else:
    print("Not a zip file")
