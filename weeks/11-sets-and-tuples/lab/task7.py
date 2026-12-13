def not_paid(members, paid):
    return set(members) - set(paid)


members = input("Members: ").split()
paid = input("Paid: ").split()
missing = not_paid(members, paid)
print("Not paid:", len(missing))
for name in sorted(missing):
    print(name)
