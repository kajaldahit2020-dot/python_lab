# Create a Rock, Scissor, Paper game. Computer chooses one randomly & ask user for input. Display You Win/Loose depending on game logic. [Ask user if he wants to replay]
import random
choices = ["rock", "scissor", "paper"]
while True:
    computer = random.choice(choices)

    user = input("Enter rock, scissor or paper: ").lower()
    print(computer)

    if user == computer:
        print("Draw")

    elif (user == "rock" and computer == "scissor") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissor" and computer == "paper"):
        print("You Win")