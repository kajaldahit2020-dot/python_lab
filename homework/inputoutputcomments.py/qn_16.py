# Ask user for a sentence and display number of words in it.
sentence = input("Enter a sentence: ")
word=sentence.count(" ") + 1
print(f"The sentence {word} words.")