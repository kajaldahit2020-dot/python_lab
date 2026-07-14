# Ask user for his/her date of birth:
# Calculate and display day of the week he/she was born on. (SUN, MON ..)
# Calculate and display his/her current age in years, months and days.
# Calculate and display number of days until next birthday.
# Create a program that takes two dates as input and calculates difference between them in terms of years.
from datetime import date, datetime
from dateutil.relativedelta import relativedelta

dob = input("Enter Date of Birth (YYYY-MM-DD): ")

birth = datetime.strptime(dob, "%Y-%m-%d").date()
today = date.today()

# Day of the week
print("Day Born:", birth.strftime("%a").upper())

# Current age
age = relativedelta(today, birth)
print("Age:", age.years, "years",
      age.months, "months",
      age.days, "days")

# Next Birthday
next_birthday = birth.replace(year=today.year)

if next_birthday < today:
    next_birthday = next_birthday.replace(year=today.year + 1)

days_left = (next_birthday - today).days

print("Days until next birthday:", days_left)

from dateutil.relativedelta import relativedelta

date1 = input("Enter first date (YYYY-MM-DD): ")
date2 = input("Enter second date (YYYY-MM-DD): ")

d1 = datetime.strptime(date1, "%Y-%m-%d")
d2 = datetime.strptime(date2, "%Y-%m-%d")

difference = relativedelta(d2, d1)

print("Difference:")
print(difference.years, "years",
      difference.months, "months",
      difference.days, "days")