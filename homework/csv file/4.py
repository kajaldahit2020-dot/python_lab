# Read file 2022-01-03.csv and display records as list of dict.
import csv
path=r'/Users/rameshtharu/Desktop/2022-01-03.csv'
with open(path, "r") as file:
    reader = csv.DictReader(file)
    data = list(reader)
print(data)