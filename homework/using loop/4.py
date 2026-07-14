# Write function that accepts string from user and returns a dictionary for occurrences of a character in it. Ex: apple => {'a': 1, 'p': 2, 'l': 1, 'e': 1}.
def count_char(string):
    word_count = {}
    for ch in string:
        if ch in word_count:
            word_count[ch]=word_count[ch]+1
        else:
            word_count[ch] = 1
    return word_count
result = count_char("apple")
print(result)