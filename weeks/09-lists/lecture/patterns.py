passwords = ["cat", "sunflower", "abc123", "blueberry"]
strong = []
for p in passwords:
    if len(p) >= 8:
        strong.append(p)
print(strong)

km = [2, 5, 10]
meters = []
for d in km:
    meters.append(d * 1000)
print(meters)

words = ["hi", "banana", "kiwi"]
longest = words[0]
for w in words:
    if len(w) > len(longest):
        longest = w
print(longest)
