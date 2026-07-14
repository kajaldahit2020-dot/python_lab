#Read file election_result.json. Find name of winner, associated party and votes obtained
import json
path = r'/Users/rameshtharu/Desktop/election_result.json'
with open(path, "r") as file:
    data = json.load(file)
print(data)
winner = data[0]

for candidate in data:
    if candidate["votes"] > winner["votes"]:
        winner = candidate

print("Winner:", winner["name"])
print("Party:", winner["party"])
print("Votes:", winner["votes"])

