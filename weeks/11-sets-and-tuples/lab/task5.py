def common_friends(first, second):
    return set(first) & set(second)


first = input("Your friends: ").split()
second = input("Their friends: ").split()
common = common_friends(first, second)
print("Common friends:", len(common))
for name in sorted(common):
    print(name)
