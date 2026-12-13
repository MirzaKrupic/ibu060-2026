def fly(moves):
    x = 0
    y = 0
    visited = {(x, y)}
    for move in moves:
        if move == "U":
            y += 1
        elif move == "D":
            y -= 1
        elif move == "L":
            x -= 1
        elif move == "R":
            x += 1
        visited.add((x, y))
    return x, y, len(visited)


print(fly("UURR"))
print(fly("UD"))
print(fly("RRLL"))
print(fly(""))
