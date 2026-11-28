import random

rolls = 0
rolled = 0
while rolled != 6:
    rolled = random.randint(1, 6)
    rolls += 1
print("Rolls until six:", rolls)
