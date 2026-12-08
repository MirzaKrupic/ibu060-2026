queue = []
for i in range(4):
    queue.append(input("Name: "))
newcomer = input("Newcomer: ")
queue.insert(0, newcomer)
print(queue)
