# Assign translation_dict as {'hello': 'hola', 'thank you': 'gracias', 'goodbye': 'adios', ...}. Ask user to input a word in English and display its translation in Spanish. If word is not found, display Translation not found
translation_dict = {
    'hello': 'hola',
    'thank you': 'gracias',
    'goodbye': 'adios'
    }
english_word = input("Enter an English word: ")
word_1=translation_dict.get(english_word,"Translation not found")
print(word_1)



