#Assign your age to variable my_age and:
#Check if your age 16
#Check if your age is not 70
#Check if you are a child (age less than 13)
#Check if you are an adult (age 20 or above)
#Check if you are eligible to vote (18+ can vote)
#Check if you are a teenager (age between 13 and 19)
#Check if you lie on passive population (below 5 and over 65 considered passive)
#Check if you are eligible for driving license (age between 18 and 65)
my_age = 16
print("age is 16:", my_age == 16) # Check if age is 16
print("age is not 70:", my_age != 70) # Check if age is not 70
print("Child:", my_age < 13) # Check if child (less than 13)
print("Adult:", my_age >= 20) # Check if adult (20 or above)
print("Eligible to vote:", my_age >= 18) ## Check if eligible to vote (18+)
print("Teenager:", 13 <= my_age <= 19) ## Check if teenager (13 to 19)
print("Passive population:", my_age < 5 or my_age > 65) # Check if passive population (below 5 or above 65)# Check if eligible for driving license (18 to 65)
print("Driving license eligible:", 18 <= my_age <= 65) # Check if eligible for driving license (18 to 65)

#== ko kam,2 ota value lai compare garne if right xa vane true else false.