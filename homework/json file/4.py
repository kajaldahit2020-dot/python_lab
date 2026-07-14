#Read file election_result.json. Find total vote casted and average vote per candidate.
import json
path = r'/Users/rameshtharu/Desktop/election_result.json'
with open(path, "r") as file:
    data = json.load(file)
total = 0
for candidate in data:
    total = total + candidate["vote"]
average = total / len(data)
print(total)
print(average)