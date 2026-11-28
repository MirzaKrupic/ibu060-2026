def double_up(amount, times):
    if times == 0:
        return amount
    return double_up(amount * 2, times - 1)


amount = int(input("Start: "))
times = int(input("Times: "))
print("Result:", double_up(amount, times))
