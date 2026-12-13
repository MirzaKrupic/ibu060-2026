def lowest_and_highest(a, b, c):
    return min(a, b, c), max(a, b, c)


a = int(input("First: "))
b = int(input("Second: "))
c = int(input("Third: "))
low, high = lowest_and_highest(a, b, c)
print("Lowest:", low)
print("Highest:", high)
