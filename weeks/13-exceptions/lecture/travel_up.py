def half(n):
    return 10 // n


def show(n):
    print(half(n))


try:
    show(0)
except ZeroDivisionError:
    print("no")
