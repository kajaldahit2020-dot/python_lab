
# Read file nobel_prize_speech.txt and display most repeated word on it.
path = r'/Users/rameshtharu/Desktop/python_lab/homework/document folder/nobel_prize_speech.txt'
with open(path, 'r')as file_obj:
    content = file_obj.read().lower()
    content_lower = content.lower().replace(" ", "").replace(",","").replace(";","").replace(".","")
words_list = content_lower.split()
print(words_list)
most_repeated_word = " "
most_repeated_count = 0
for word in words_list:
  occurence = words_list.count(word)
  if occurence > most_repeated_count:
    most_repeated_count = occurence
    most_repeated_word = word
print(most_repeated_word)