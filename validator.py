import json

#Load data
with open("data.json")as file:
    data = json.load(file)

#Define valid actions
valid_actions = ["login", "like", "comment"]

#Process events
for event in data:
    action = event["action"]

    if action in valid_actions:
        print("Valic action: ", action)
    else:
        print("Invalid action:", action)
        