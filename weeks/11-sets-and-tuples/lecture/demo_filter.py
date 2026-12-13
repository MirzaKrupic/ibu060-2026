def find_banned(text, banned):
    words = set(text.lower().split())
    return sorted(words & banned)


banned = {"free", "prize", "scam"}
print(find_banned("Free prize click now", banned))
print(find_banned("hello friend", banned))
print(find_banned("free free FREE", banned))
