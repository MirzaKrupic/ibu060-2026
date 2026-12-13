def share(pencils, pupils):
    return pencils // pupils, pencils % pupils


pencils = int(input("Pencils: "))
pupils = int(input("Pupils: "))
each, left = share(pencils, pupils)
print("Each:", each)
print("Left over:", left)
