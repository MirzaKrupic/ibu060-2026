try:
    with open("volume.txt") as file:
        volume = int(file.read())
except FileNotFoundError:
    volume = 5
if volume < 10:
    volume = volume + 1
with open("volume.txt", "w") as file:
    file.write(str(volume) + "\n")
print("Volume:", volume)
