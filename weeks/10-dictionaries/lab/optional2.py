seen = {}

word = input("Word: ")
answer = "No repeat"
for letter in word:
    if letter in seen:
        answer = "Repeat: " + letter
        break
    seen[letter] = True
print(answer)
