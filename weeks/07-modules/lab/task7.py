import random

roll1 = random.randint(1, 6)
roll2 = random.randint(1, 6)
print("Player 1:", roll1)
print("Player 2:", roll2)
if roll1 > roll2:
    print("Player 1 wins")
elif roll2 > roll1:
    print("Player 2 wins")
else:
    print("Draw")
