# Create a csv file std2.csv with columns: Name, Age, Grade. Add 5 records to it using list of dict.
header =['Name', 'Age', 'Grade']
data = [
    {"Name": "Ram", "Age": 20, "Grade": "A"},
    {"Name": "Hari", "Age": 21, "Grade": "B"},
    {"Name": "Sita", "Age": 19, "Grade": "A"},
    {"Name": "Gita", "Age": 22, "Grade": "C"},
    {"Name": "Shyam", "Age": 20, "Grade": "B"}
]
import csv
path = r'/content/std2.csv'
with open(path, "w") as file:
    field_names = ["Name", "Age", "Grade"]
    writer = csv.DictWriter(file, fieldnames=field_names)
    writer.writeheader()
    writer.writerows(data)