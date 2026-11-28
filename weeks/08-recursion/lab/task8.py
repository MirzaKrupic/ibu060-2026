def hanoi_moves(disks):
    if disks == 0:
        return 0
    return 2 * hanoi_moves(disks - 1) + 1


disks = int(input("Disks: "))
print("Moves:", hanoi_moves(disks))
