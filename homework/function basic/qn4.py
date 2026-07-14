# 4.Write a function count_vowels(string) return the number of vowels in a given string.
def count_vowels(string):
    string_lower = string.lower()
    count = string_lower.count('a') + string_lower.count('e') + string_lower.count('i') + string_lower.count('o') + string_lower.count('u') 

    return count
print(count_vowels("hello world"))