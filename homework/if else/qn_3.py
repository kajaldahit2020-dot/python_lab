#Ask user for name, age and salary. Display if user is eligible for a loan in format: Ram, You are [not] eligible for loan. (Eligibility Rule: Age between 21 and 60, salary at least 30K)
age=int(input("Enter your age: "))
salary=int(input("Enter your salary: "))
if 21 <= age <= 60 and salary >= 30000:
    print(f"You are eligible for loan.")
else:
    print(f"You are not eligible for loan.")
