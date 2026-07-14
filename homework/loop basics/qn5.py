#Assign list with numbers. Find the second largest number in it using for loop.
numbers = [10, 25, 8, 45, 30, 15]
largest = max(numbers)
second = 0
for i in numbers:
    if i > second and i != largest:
        second = i
print(second)