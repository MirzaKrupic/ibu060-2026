def load(filename):
    book = {}
    with open(filename) as f:
        for line in f:
            name, phone = line.strip().split(",")
            book[name] = phone
    return book


def save(book, filename):
    with open(filename, "w") as f:
        for name in book:
            f.write(name + "," + book[name] + "\n")


book = load("contacts.txt")
book["eli"] = "062-333"
save(book, "contacts.txt")
print(len(book), "contacts saved")
