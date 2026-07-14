#Assign set as {1, 4, 5, 7, 8, 12}. Generate new list evaluated_data using for loop such that odd number is doubled and even number is tripled. If you encounter 4, skip evaluation for this and it you see 8, stop the loop.
my_set = {1, 4, 5, 7, 8, 12}
evaluated_data = []
for i in my_set:
    if i == 8:
        break 
    elif i == 4:
        continue 
    elif i % 2 == 0:
        evaluated_data = i * 3 
        print(evaluated_data)
    elif i % 2 != 0:
        evaluated_data= i * 2
        print(evaluated_data)
