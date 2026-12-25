with open("story.txt") as f:
    words = f.read().split()

with open("count.txt", "w") as f:
    f.write(str(len(words)) + "\n")

print("Words:", len(words))
