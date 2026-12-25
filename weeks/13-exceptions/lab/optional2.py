mistakes = 0
total = 0
for i in range(5):
    try:
        total = total + int(input("Number: "))
    except ValueError:
        mistakes = mistakes + 1
print("Mistakes:", mistakes)
print("Sum:", total)
