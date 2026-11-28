def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def rev(s):
    if s == "":
        return ""
    return rev(s[1:]) + s[0]


def power(b, e):
    if e == 0:
        return 1
    return b * power(b, e - 1)


print(factorial(0))
print(rev("ab"))
print(power(2, 3))
