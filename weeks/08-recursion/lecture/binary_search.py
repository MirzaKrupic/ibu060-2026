calls = 0


def find(data, x, lo, hi):
    global calls
    calls += 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if data[mid] == x:
        return mid
    if data[mid] < x:
        return find(data, x, mid + 1, hi)
    return find(data, x, lo, mid - 1)


def find_loop(data, x):
    steps = 0
    for i in range(len(data)):
        steps += 1
        if data[i] == x:
            break
    return steps


for n in (1000, 1000000):
    data = list(range(n))
    calls = 0
    find(data, n + 5, 0, n - 1)          # a value that is not in the list: the worst case
    print(n, "items: loop", find_loop(data, n + 5), "steps, recursion", calls, "calls")
