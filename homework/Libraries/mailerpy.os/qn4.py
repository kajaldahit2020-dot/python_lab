# Create a program that counts and dispays number of exercises done in each course module. Show output as: [{Module: Basics, Exercise: 10, Lines of Code: 100}, {..}]
import csv

module_data = {}
path = r'/courses.csv'
with open(path, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        module = row["module"]
        lines = int(row["lines"])

        if module not in module_data:
            module_data[module] = {
                "Module": module,
                "Exercise": 0,
                "Lines of Code": 0
            }

        module_data[module]["Exercise"] += 1
        module_data[module]["Lines of Code"] += lines

result = list(module_data.values())
print(result)