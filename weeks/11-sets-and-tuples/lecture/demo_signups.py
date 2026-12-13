def count_new(old, new):
    known = set()
    for email in old:
        known.add(email.lower())
    wanted = set()
    for email in new:
        wanted.add(email.lower())
    return len(wanted - known)


old = ["a@x.com"]
new = ["A@x.com", "b@x.com", "b@x.com"]
print(count_new(old, new))
print(count_new([], ["a@x.com", "b@x.com"]))
print(count_new(["a@x.com", "b@x.com"], ["B@x.com"]))
