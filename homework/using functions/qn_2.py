# Store my_num as [1, 4, 7, 9, 12, 18]. Used filter function to select multiple of 3.
my_name = [1, 4, 7, 9, 12, 18]
result = list(filter(lambda x: x % 3 == 0, my_name))
print(result)
