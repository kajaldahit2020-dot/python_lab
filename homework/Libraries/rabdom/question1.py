# Create a guessing game. Computer has to randomly select a number between 1 to 10 and then ask user to guess it. If user guesses correctly display Congratulations!! You Win else display, You Loose. Number was {num}.
import random
num = random.randint(1, 10)
guess = int(input("guess a number between 1 and 10: "))
if guess == num:
    print("congratulation !! you win")
else:
    print("you loose. number was", {num})
