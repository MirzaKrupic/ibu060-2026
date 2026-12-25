def safe_int(text):
    try:
        return int(text)
    except ValueError:
        return 0


total = safe_int("x") + 1
print(total)

try:
    with open("notes.txt") as f:
        text = f.read()
        print(text)
except FileNotFoundError:
    print("missing")

people = 0
try:
    share = 12 // people
    print(share)
except ZeroDivisionError:
    print("nobody")
