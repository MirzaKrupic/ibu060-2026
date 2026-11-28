def contains_letter(word, letter):
    if word == "":
        return False
    if word[0] == letter:
        return True
    return contains_letter(word[1:], letter)


word = input("Word: ")
letter = input("Letter: ")
if contains_letter(word, letter):
    print("Yes")
else:
    print("No")
