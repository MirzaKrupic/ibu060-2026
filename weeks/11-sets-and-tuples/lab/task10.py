needed = set(input("Needed: ").split())
packed = set(input("Packed: ").split())
if needed <= packed:
    print("Ready to go")
else:
    print("Not ready")
print("Extra items:", len(packed - needed))
