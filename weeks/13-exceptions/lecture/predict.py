# 1
print("a")
try:
    print(int("7"))
    print(10 // 0)
    print("b")
except ZeroDivisionError:
    print("c")
print("d")

# 2 (type 0)
try:
    n = int(input("n: "))
    print(12 // n)
except ValueError:
    print("V")
except ZeroDivisionError:
    print("Z")

# 3
try:
    x = int("42")
except ValueError:
    print("bad")
else:
    print("good", x)
finally:
    print("end")

# 5
def pick(items, i):
    try:
        return items[i]
    except IndexError:
        return "none"


data = ["a", "b"]
print(pick(data, 1), pick(data, 5))
