from functools import cache

calls = 0


def fib(n):
    global calls
    calls += 1
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


cache_calls = 0


@cache
def fib_cached(n):
    global cache_calls
    cache_calls += 1
    if n <= 1:
        return n
    return fib_cached(n - 1) + fib_cached(n - 2)


for n in (10, 20, 30):
    calls = 0
    cache_calls = 0
    fib_cached.cache_clear()
    fib(n)
    fib_cached(n)
    print(f"fib({n}): plain {calls} calls, with @cache {cache_calls} calls")
