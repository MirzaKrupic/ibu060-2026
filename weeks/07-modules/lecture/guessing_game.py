import random

secret = random.randint(1, 100)
tries = 0
while True:
    guess = int(input("Guess: "))
    tries += 1
    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("Correct in", tries, "tries!")
        break
