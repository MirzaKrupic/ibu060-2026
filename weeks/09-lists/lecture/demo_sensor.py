readings = [12, 15, 21, 18, 24, 30]
limit = 20

for i in range(len(readings) - 2):
    window = readings[i:i + 3]
    average = sum(window) / 3
    if average > limit:
        print(window, average, "WARNING")
    else:
        print(window, average)
