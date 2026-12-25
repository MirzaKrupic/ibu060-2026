try:
    km = int(input("Kilometers: "))
    minutes = int(input("Minutes: "))
    speed = km * 60 // minutes
except ValueError:
    print("Numbers only")
except ZeroDivisionError:
    print("Time cannot be zero")
else:
    print("Speed:", speed, "km/h")
finally:
    print("Trip checked")
