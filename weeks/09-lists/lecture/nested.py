grid = [[1, 2, 3], [4, 5, 6]]

print(grid[1])
print(grid[1][2])

total = 0
for row in grid:
    for n in row:
        total = total + n
print(total)
