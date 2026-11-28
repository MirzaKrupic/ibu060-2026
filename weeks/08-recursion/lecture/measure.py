import time

calls = 0


def fib(n):
    global calls
    calls += 1
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


start = time.perf_counter()
result = fib(25)
seconds = time.perf_counter() - start
print(result, calls, seconds)
