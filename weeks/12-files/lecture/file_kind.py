def kind(filename):
    with open(filename, "rb") as f:
        head = f.read(4)
    if head == bytes([137, 80, 78, 71]):
        return "PNG image"
    if head == bytes([37, 80, 68, 70]):
        return "PDF document"
    if head[:2] == bytes([80, 75]):
        return "ZIP archive"
    return "unknown"


for name in ["logo.png", "paper.pdf", "data.zip", "notes.txt"]:
    print(name, "->", kind(name))
