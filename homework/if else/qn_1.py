#Ask user for name and birth year. Calculate and display if he/she can vote in format: Ram, You are [not] eligible for voting. (Note: 18+ people can vote)
name = input("Enter your name: ")
birth_year = int(input("Enter your birth year: "))
age=2026-birth_year
if age >= 18:
    print(f"You are eligible for voting.")
else:
    print(f"You are not eligible for voting.")

