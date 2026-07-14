#Load info.json file. Convert the data in list of dictionary like [{"phone": "9843", "name": "Rabindra", "age": 30, "course": "Python"}, ....]. Save coverted data in info.csv file.
import json
path = r'/content/info.json'
with open(path, 'r')as file_obj:
  content=json.load(file_obj)
  print(content)
  print(type(content))
  students = []
  for phone, details in content.items():
   student = {
    "phone":phone,
    "name":details["name"],
    "age":details["age"],
    "course":details["course"]
  }
   students.append(student)

field_name=["phone", "name", "age", "course"]
import csv
with open(path, 'w')as file_obj:
     csv_writer = csv.DictWriter(file_obj, fieldnames=field_name)
     csv_writer.writeheader()
     csv_writer.writerows(students)
     

