import random

chance = random.randint(0, 100)
print("Chance of rain:", str(chance) + "%")
if chance >= 50:
    print("Take an umbrella")
else:
    print("No umbrella needed")
