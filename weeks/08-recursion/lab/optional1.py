def paths(rows, cols):
    if rows == 1 or cols == 1:
        return 1
    return paths(rows - 1, cols) + paths(rows, cols - 1)


rows = int(input("Rows: "))
cols = int(input("Columns: "))
print("Paths:", paths(rows, cols))
