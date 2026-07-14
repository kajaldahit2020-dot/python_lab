#Convert the file election_result.json in csv format and save it as election_result.csv.
import json
import csv
path = r'/Users/rameshtharu/Desktop/election_result.json'
with open (path, "r") as file:
    data = json.load(file)
with open(path, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "party", "vote"])
    writer.writeheader()
    writer.writerows(data)
print(f"election_result.csv created successfully.")