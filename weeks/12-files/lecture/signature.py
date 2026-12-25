with open("logo.png", "rb") as f:
    head = f.read(4)

if head == bytes([137, 80, 78, 71]):
    print("a PNG image")
else:
    print("not a PNG")
