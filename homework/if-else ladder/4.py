#Ask user for two numbers and display the largest in format: The largest number is 5num1 = float(input("Enter first number: "))
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
if num1 > num2:
    print(f"The largest number is {num1}")
else:
    print(f"The largest number is {num2}")

