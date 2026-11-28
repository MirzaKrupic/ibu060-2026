import math

minutes = int(input("Minutes: "))
full = math.floor(minutes / 60)
started = math.ceil(minutes / 60)
print("Full hours:", full)
print("Started hours:", started)
print("Fee:", started * 3)
