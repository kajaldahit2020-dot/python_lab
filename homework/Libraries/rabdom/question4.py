# Create a Hangman game. Ask user for level: Easy, Difficult and Hard. Words for game has to be taken from json file that has words separated on the basis of level. If user is able to guess word in 5 attempt display You Win else You Loose, Word was {word}. [Note: 1st & last letter has to be pre-filled and there should be short description as hint for each word].
import random
import json

file = open("words.json", "r")
data = json.load(file)

level = input("Choose level (easy/difficult/hard): ").lower()

item = random.choice(data[level])

word = item["word"]
hint = item["hint"]

print("Hint:", hint)

display = word[0] + "_" * (len(word)-2) + word[-1]
print(display)

attempt = 5

while attempt > 0:

    guess = input("Guess the word: ").lower()

    if guess == word:
        print("You Win")
        break

    else:
        attempt -= 1
        print("Wrong Guess")
        print("Attempts Left:", attempt)

else:
    print("You Loose")
    print("Word was:", word)