#You have employee record details in file employee_info.csv. Your company is hosting a party and needs to plan drink logistics. Write a program that reads the employee_info.csv file, calculates each employee's age using the previously defined function, and determines whether the employee is eligible to drink. Then generate a JSON file named drink_logistic.json in the format {"hard_drink": 5, "soft_drink": 5}, based on the number of employees who can drink and those who cannot.
import csv
import json

from raising_file.q_1 import can_drink
from raising_file.q_2 import get_age



with open("employee_info.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            age = get_age(row["birth_year"])
            if can_drink(age):
                hard_drink += 1
            else:
                soft_drink += 1
        except Exception as e:
            print("Error:", e)
drink_data = {
    "hard_drink": hard_drink,
    "soft_drink": soft_drink
}
with open("drink_logistic.json", "w") as file:
    json.dump(drink_data, file, indent=4)
print("drink_logistic.json created successfully.")
