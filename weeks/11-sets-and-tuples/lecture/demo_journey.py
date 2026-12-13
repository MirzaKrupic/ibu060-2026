def journey(start, end):
    start_h, start_m = start
    end_h, end_m = end
    minutes = (end_h * 60 + end_m) - (start_h * 60 + start_m)
    return minutes // 60, minutes % 60


print(journey((9, 45), (11, 20)))
print(journey((8, 30), (8, 50)))
print(journey((6, 15), (14, 15)))
