def stars(n):
    if n == 0:
        return ""
    return "*" + stars(n - 1)


def triangle(size):
    if size > 0:
        triangle(size - 1)
        print(stars(size))


size = int(input("Size: "))
triangle(size)
