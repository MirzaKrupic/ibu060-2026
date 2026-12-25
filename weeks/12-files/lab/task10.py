copied = 0
with open("source.bin", "rb") as source:
    with open("copy.bin", "wb") as target:
        chunk = source.read(4)
        while chunk:
            target.write(chunk)
            copied = copied + len(chunk)
            chunk = source.read(4)
with open("source.bin", "rb") as file:
    first = file.read()
with open("copy.bin", "rb") as file:
    second = file.read()
print("Copied:", copied)
if first == second:
    print("Same")
else:
    print("Different")
