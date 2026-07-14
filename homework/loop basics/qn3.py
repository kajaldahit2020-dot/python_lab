#Assign num_set as {1, 3, 5, 7, 9}. Using loop, find odd numbers and their product
num_set={1, 3, 5, 7, 9}
product = 1
for num in num_set:
    if num % 2 !=0:
        product = product * num
print(f"odd numbers and their product:", product)
