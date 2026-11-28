def power(b, e):
    if e == 0:
        return 1
    return b * power(b, e - 1)


def show_before(n):
    if n > 0:
        print(n)
        show_before(n - 1)


def show_after(n):
    if n > 0:
        show_after(n - 1)
        print(n)


def rev(s):
    if s == "":
        return ""
    return rev(s[1:]) + s[0]


def f(n):
    if n <= 1:
        return n
    return f(n - 1) + f(n - 2)


print(power(3, 3))
show_before(3)
show_after(3)
print(rev("tap"))
print(f(5))
