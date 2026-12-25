with open("a.bin", "rb") as src:
    with open("b.bin", "wb") as dst:
        chunk = src.read(2)
        while chunk:
            dst.write(chunk)
            chunk = src.read(2)
