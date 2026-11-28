def square_sum(n):
    if n == 0:
        return 0
    return n * n + square_sum(n - 1)


n = int(input("Number: "))
print("Sum:", square_sum(n))
