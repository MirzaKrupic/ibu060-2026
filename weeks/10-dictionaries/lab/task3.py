counts = {}

word = input("Word: ")
for letter in word:
    counts[letter] = counts.get(letter, 0) + 1

for letter in counts:
    print(letter, counts[letter])
