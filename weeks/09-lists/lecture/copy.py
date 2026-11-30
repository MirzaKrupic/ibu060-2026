a = [1, 2, 3]
b = a
b.append(4)
print(a)

c = [1, 2, 3]
d = c.copy()
e = c[:]
d.append(4)
print(c)
print(e)
print(c is d, c == e)
