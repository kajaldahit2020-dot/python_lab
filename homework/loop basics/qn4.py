#Assign num as 7. Display it's factorial using both for and while loops.
num = 7
factorial = 1
for i in range(1, num ):
    factorial = factorial * i
print(factorial)



num = 7
fact = 1
i = 1
while i <= num:
    fact = fact* i
    i = i + 1
print("Factorial =", fact)

