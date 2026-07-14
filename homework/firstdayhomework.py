#Write a code to display Hello, Python!
print("hello ,python!")

#Normal human temperature is 98.6 °F. Convert it to Celsius. C = (F - 32)/1.8
f = 98.6
c = (f-32)/1.8
print(c)
#Calculate simple interest for Rs. 50,000 at rate 6.5% p.a for 4 years. SI = PTR/100
P = 50000
R = 6.5
T = 4 
SI = (P * T * R) / 100
print("Simple Interest =", SI)
#Calculate area & perimeter of circle with diameter 12 cm. A=πr², P=2πr
d = 12
pi = 3.14
r = d / 2
A = pi * r * r
P = 2 * pi * r
print("Area =", A)
print("Perimeter =", P)
#Calculate the total seconds in 3 hours, 20 minutes and 45 seconds.
hours = 3
minutes = 20
second = 45
total_second = ((hours * 3600) +(minutes * 60) + (second) )   
print(total_second)
#Calculate the average of 5 subjects where marks are: 78, 85, 62, 90, 88.
marks1 = 78
marks2 = 85
marks3 = 62
marks4 = 90
marks5 = 88
average = (marks1 + marks2 + marks3 + marks4 + marks5) / 5
print(average)
#Convert the distance of 15 kilometers to miles. 1 km = 0.621371 miles.
km = 15
miles = km * 0.621371
print(miles)
#Calculate the BMI for a person with weight 70 kg and height 1.75 m. BMI = wt / ht²)
weight = 70
height = 1.75
BMI = (weight / height **2)
print(BMI)
#Create a variable to store your name and print it
name = "kajal tharu"
print("name : " , name)
#Create a variable to store your age and print it
age = 24
print("age : ", age)
#Create a constant to store the value of pi (3.14159) and print it
pi = 3.14159
print(pi)
#Create a variable to store a boolean value (is_nepali) and print it
is_nepali = True
print(is_nepali)
is_nepali = False
print(is_nepali)
#Assign num_int as 15. Display its datatype. Convert it to float and string, display again
num_int = 15
print(type(num_int))
num_float = float(num_int)
num_str = str(num_int)
print(num_float)
print(num_str)
#Assign num_str as "25". Add 10 to it after data type conversion and print the result
num_str = 25
result = (num_str + 10)
print(result)
#Assign float_num as 10.5. Convert it to string, add '10' and print the result
float = 10.5

#Assign is_active as True. Convert it to string and print the result and its data type
is_active = True
#Assign num_1 as '5' and num_2 as '2.5'. Convert both to float and print their sum
num_1 = 5
num_2 = '2.5'
#sum_result = float(num_1) + float(num_2)
