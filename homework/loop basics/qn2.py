#Assign num_tuple as (1, 4, 7, 12, 20). Using loop, find even numbers and their sum
num_tuple = (1, 4, 7, 12, 20)
sum_even = 0
for num in num_tuple:
    if num % 2 == 0:
        sum_even = sum_even + num
print(f"Sum of even numbers:", sum_even)