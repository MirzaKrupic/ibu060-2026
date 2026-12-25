attempts = 0
while attempts < 3:
    try:
        seats = int(input("Seats: "))
        print("Booked", seats)
        break
    except ValueError:
        attempts += 1
        print("Try again")
if attempts == 3:
    print("Too many wrong tries")
