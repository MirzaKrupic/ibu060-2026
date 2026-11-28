def f(n):
    if n <= 1:
        return n
    return f(n - 1) + f(n - 2)


for n in range(8):
    print(f(n))
