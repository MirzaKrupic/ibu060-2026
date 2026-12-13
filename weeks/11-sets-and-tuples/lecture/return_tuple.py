def split_time(sec):
    return sec // 60, sec % 60


m, s = split_time(135)
print(m, s)
print(split_time(135))
