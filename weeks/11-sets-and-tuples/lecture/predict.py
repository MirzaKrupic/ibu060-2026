t = (10, 20, 30, 40)
print(t[1:3])
print(len(t))


def pair(x):
    return x, x * x


print(pair(4))

data = [1, 2, 2, 3, 3, 3]
print(len(set(data)))

a = {1, 2, 3}
b = {3, 4}
print(sorted(a | b))
print(sorted(a - b))
print(sorted(a & b))

s = {1, 2}
s.add(2)
s.add(5)
print(len(s))
