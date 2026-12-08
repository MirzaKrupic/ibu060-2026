german = {"hello": "hallo", "thanks": "danke", "water": "wasser", "bread": "brot", "house": "haus"}

word = input("German word: ")
answer = "No translation"
for english, translation in german.items():
    if translation == word:
        answer = "English: " + english
print(answer)
