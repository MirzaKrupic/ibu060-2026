# predict the output of each part before you run it
with open("pets.txt") as f:
    first = f.readline()
    second = f.readline()
print(second.strip())

with open("log.txt", "w") as f:
    f.write("c\n")
with open("log.txt") as f:
    print(len(f.readlines()))

data = bytes([65, 66, 67])
print(data[1], len(data))
