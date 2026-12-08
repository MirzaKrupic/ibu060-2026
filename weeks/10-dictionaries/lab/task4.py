german = {"hello": "hallo", "thanks": "danke", "water": "wasser", "bread": "brot", "house": "haus"}

word = input("Word: ")
if word in german:
    print("German:", german[word])
else:
    print("No translation")
