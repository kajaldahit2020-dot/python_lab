# Store my_num as [1, 4, 7]. Used map function to calculate cube of each number.
my_num = [1, 4, 7]
each_number_cube = list(map(lambda x: x**3, my_num))
print(each_number_cube)