# Read file 2022-01-03.csv and display records as list of list.
import csv
path=r'/Users/rameshtharu/Desktop/2022-01-03.csv'
with open(path, "r") as file:
    reader = csv.reader(file)
    data = list(reader)
print(data)