import os

if os.path.exists("visits.txt"):
    with open("visits.txt") as f:
        visits = int(f.read())
else:
    visits = 0

visits = visits + 1
with open("visits.txt", "w") as f:
    f.write(str(visits))

print("Visit number", visits)
