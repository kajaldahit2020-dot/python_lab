# Modify this game so that user has three attempt to guess. For incorrect guess, display Incorrect!! Guess higher/lower number depending upon if number guessed by user is lower or higher. If user can't guess in 3 attempt display You Loose. Number was {num}.
import random
num = random.randint(1, 10)
for i in range(3):
    guess = int(input("Guess a number between 1 and 10: "))
    if guess == num:
        print("Congratulations!! You Win")
        break

    elif guess < num:
        print("Incorrect!! Guess higher number")

    else:
        print("Incorrect!! Guess lower number")

else:
    print("You Loose. Number was", num)
