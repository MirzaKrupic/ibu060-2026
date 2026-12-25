try:
    bill = int(input("Bill: "))
    friends = int(input("Friends: "))
    print("Each:", bill // friends)
except ZeroDivisionError:
    print("Nobody to pay")
except ValueError:
    print("Wrong input")
