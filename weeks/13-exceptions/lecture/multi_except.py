try:
    a = int(input("A: "))
    b = int(input("B: "))
    print(a // b)
except (ValueError, ZeroDivisionError) as error:
    print("Problem:", error)
