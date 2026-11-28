import random

sentence = input("Enter a sentence: ")
words = sentence.split()
random.shuffle(words)
print(" ".join(words))
