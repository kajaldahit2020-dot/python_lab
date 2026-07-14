# Write a function that takes a string and returns number of lowercase characters in it. Ensure TypeError is handled.
def lowercase(text):
    try:
        count = 0
        for i in text:
            if i.islower():
                count = count + 1
        return count
    except TypeError:
     print("input must be a string")