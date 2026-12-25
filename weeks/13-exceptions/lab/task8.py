guests = ["Alma", "Boris", "Cana", "Dino", "Emir"]
try:
    seat = int(input("Seat: "))
    print("Guest:", guests[seat - 1])
except IndexError:
    print("No such seat")
except ValueError:
    print("Wrong input")
