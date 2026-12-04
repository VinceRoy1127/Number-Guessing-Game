import random

#Variables
message = int(input("Welcome to the game! What is your guess: "))
random_num = random.randint(0, 100)
guesses = 0

while True:
    if random_num == message:
        print(f"Congrats! You found the random number, it was {random_num}. You found it in {guesses}")
        break
    elif random_num < message:
        message = int(input("Too High, try again: "))
        guesses += 1
    elif random_num > message:
        message = int(input("Too Low, try again: "))
        guesses += 1