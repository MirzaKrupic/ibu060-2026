code = {"a": "4", "e": "3", "i": "1", "o": "0", "s": "5"}

text = input("Text: ")
secret = ""
for letter in text:
    secret = secret + code.get(letter, letter)
print("Secret:", secret)

back = {}
for letter in code:
    back[code[letter]] = letter

plain = ""
for symbol in secret:
    plain = plain + back.get(symbol, symbol)
print("Plain:", plain)
