def count_letters(word):
    counts = {}
    for letter in word:
        counts[letter] = counts.get(letter, 0) + 1
    return counts


first = input("First word: ")
second = input("Second word: ")
if count_letters(first) == count_letters(second):
    print("Anagrams")
else:
    print("Not anagrams")
