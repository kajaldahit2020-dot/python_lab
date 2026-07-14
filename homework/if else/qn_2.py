#Ask user for num_1 and num_2. Display if num_1 is divisible by num_2 in format: 15 is [not] divisible by 3
num_1 = int(input("Enter first number: "))
num_2 = int(input("Enter second number: "))
if num_1 % num_2 == 0:
    print(f"{num_1} is divisible by {num_2}")
else:
    print(f"{num_1} is not divisible by {num_2}")

