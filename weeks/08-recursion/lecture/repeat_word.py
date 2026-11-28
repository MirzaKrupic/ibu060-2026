def repeat_word(word, n):
    if n == 0:
        return ""
    return word + repeat_word(word, n - 1)


print(repeat_word("ha", 3))
print(repeat_word("ab", 1))
print(repeat_word("x", 0))
