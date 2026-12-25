lane = 0
while lane < 1 or lane > 5:
    try:
        lane = int(input("Lane: "))
    except ValueError:
        lane = 0
print("Lane", lane)
