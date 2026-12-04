import random

#Variables
difficulty = int(input("For Easy and Hard type either 1 or 2 (Easy for infinite and hard for 6 trys): "))
random_num = random.randint(0, 100)
message = int(input("Welcome to the game! What is your guess: "))
guesses = 0
guess_amount = 5

#Game Loop
while True:
    if difficulty == 2 and guesses == guess_amount:
        print(f"Sorry, the number was {random_num}")
        break
    if random_num == message:
        print(f"Congrats! You found the random number, it was {random_num}. You found it in {guesses}")
        break
    elif random_num < message:
        message = int(input("Too High, try again: "))
        guesses += 1
    elif random_num > message:
        message = int(input("Too Low, try again: "))
        guesses += 1