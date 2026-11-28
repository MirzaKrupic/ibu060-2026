def steps_to_one(n):
    if n == 1:
        return 0
    if n % 2 == 0:
        return 1 + steps_to_one(n // 2)
    return 1 + steps_to_one(3 * n + 1)


start = int(input("Start: "))
print("Steps:", steps_to_one(start))
