guests = []
for i in range(4):
    guests.append(input("Guest: "))
cancelled = input("Cancelled: ")
guests.remove(cancelled)
print(guests)
