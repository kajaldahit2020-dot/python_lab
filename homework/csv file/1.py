# Create a csv file std_1.csv with columns: Name, Age, Grade. Add 5 records to it using list of list.
header=['name', 'age', 'grade']
data = [
    ["Ram", 20, "A"],
    ["Hari", 21, "B"],
    ["Sita", 19, "A"],
    ["Gita", 22, "C"],
    ["Shyam", 20, "B"]
]
import csv
path = r'/content/std_1.csv'
with open(path, "w") as file:
    writer = csv.writer(file)
    writer.writerow(header)
    writer.writerows(data)
