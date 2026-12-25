numbers = []
for i in range(1, 5):
    numbers.append(int(input("Level " + str(i) + ": ")))
data = bytes(numbers)
with open("levels.bin", "wb") as file:
    file.write(data)
print("Bytes written:", len(data))
