def different_names(names):
    return set(names)


names = input("Visitors: ").split()
unique = different_names(names)
print("Visits:", len(names))
print("Different visitors:", len(unique))
