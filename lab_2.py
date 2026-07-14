fruit= "apple"
fruit_upper= fruit.isupper()
print(fruit)
print(fruit_upper)
my_num = '256a'
print(type(my_num))
my_str= 'apple2'
is_alpha= 'apple$2'
is_alpha=my_str.isalnum()
print(is_alpha)
file_name = "abc.jpg"
is_txt_file = file_name.endswith(".text")
print(is_txt_file)
# strip, splot, join, fund, nindex
price_1 = "$ 20"
price_2 = "$30"
price_1_clean = price_1.lstrip("$ ")
print(price_1_clean)
# strip, splot, joinm fund, nindex
price_1 = "$20 only"
price_2 = "$ 30 only"
print_1_clean = price_1.lstrip("$ ") .rstrip(" only")
print(price_1_clean)
my_str = "#!#test##"
str_clean = my_str.strip("!#")
print(str_clean)
#split
student_name = " ram,shyam,gita,rita"
student_new = student_name.split(",")
print(student_new)
fruits_name = ['apple','banana','mango']
joined_data = "-".join(fruits_name)
print(joined_data)
statement = "python is fun"
found_index = statement.find("is")
print(found_index)
statement = "python is fun"
found_index = statement.index("is")
print(found_index)
statement = "python is fun"
new_statement = statement.replace("python","data")
print(new_statement)
count_of_a = statement.count("is")
print(count_of_a)

               
               
