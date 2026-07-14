# Store a fruits names in a list. Generate a new list from it such that if fruit name starts with a/A then it has to be converted to uppercase else it has to be converted to lowercase. Use both for loop and list comprehension.
fruits = ["apple", "Banana", "Avocado", "mango", "orange"]
new_list = []
for fruit in fruits:
    if fruit[0] == 'a' or fruit[0] == 'A':
        new_list.append(fruit.upper())
    else:
        new_list.append(fruit.lower())
print(new_list)


#using comprehension
fruits = ["apple", "Banana", "Avocado", "mango", "orange"]
new_list = [fruit.upper() if fruit[0] in "aA" else fruit.lower()
            for fruit in fruits]
print(new_list)


