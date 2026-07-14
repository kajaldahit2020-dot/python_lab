# Write a function shuffle_for_flash_game that takes num_of_player as input and return shuffled cards in form [{"p1": [c_1, c_2, c_3]}, …. {"pn": [c4, c5, c6]}]
# Marketing team has a csv of user eligible in lucky draw. It has headers Name, Number, Email, Address. You need to create program that randomly selects three luck winner & send mail to them as: Congratulation!! {Name}. You won. [Create csv file yourself]
# Create a folder all_doc. Inside it create multiple python and doc files manually. Write a program that separates python and doc files into two different folder python_files and doc_files respectively. At end display number of files moved to each folder.

import random

def shuffle_for_flash_game(num_of_player):
    suits = ["H", "D", "C", "S"]
    ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

    cards = [rank + suit for suit in suits for rank in ranks]

    random.shuffle(cards)

    result = []

    for i in range(num_of_player):
        player_cards = cards[i*3:(i+1)*3]
        result.append({f"p{i+1}": player_cards})

    return result

players = int(input("Enter number of players: "))
print(shuffle_for_flash_game(players))
