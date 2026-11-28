def trace(n):
    if n == 0:
        return
    print("down", n)
    trace(n - 1)
    print("up", n)


trace(2)
