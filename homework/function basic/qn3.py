# 3.Write a function is_palindrome(string) to check if a given string is palindrome or not. Return True if it is palindrome else return False.
def is_palindrome(string):
    return string == string[::-1]
text = input("enter a string: ")
if is_palindrome(text):
    print(f"'{text}' is a palindrome")
else:
    print(f"'{text}' is not a palindrome")
