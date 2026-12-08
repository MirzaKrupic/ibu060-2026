times = []
for i in range(5):
    times.append(int(input("Time: ")))
backup = times.copy()
times.sort()
print("Run order:", backup)
print("Sorted:", times)
