secret = "4821"
attempts = 0
opened = False
while attempts < 3 and not opened:
    pin = input("PIN: ")
    try:
        int(pin)
    except ValueError:
        print("Digits only")
    else:
        if pin == secret:
            opened = True
            print("Welcome")
        else:
            print("Wrong PIN")
    attempts += 1
if not opened:
    print("Locked")
