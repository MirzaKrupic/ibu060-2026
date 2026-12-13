def distance(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


x1 = int(input("X1: "))
y1 = int(input("Y1: "))
x2 = int(input("X2: "))
y2 = int(input("Y2: "))
print("Distance:", distance((x1, y1), (x2, y2)))
