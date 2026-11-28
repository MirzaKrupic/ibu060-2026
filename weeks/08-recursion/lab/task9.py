def hanoi(disks, source, target, spare):
    if disks > 0:
        hanoi(disks - 1, source, spare, target)
        print("Move disk", disks, "from", source, "to", target)
        hanoi(disks - 1, spare, target, source)


disks = int(input("Disks: "))
hanoi(disks, "A", "C", "B")
