import json
friends = {"Dan": [20, "London", 3234342], "Maria": [25, "Madrid", 43525222]}

# The JSON module has two functions for serialzing Python objects in JSON format
# Dump which saves the data to a file on disk
# Dump s, which takes the python object and returns a JSON encoded string.

with open('friends.json', 'w') as f:
    json.dump(friends, f, indent=4)

json_string = json.dumps(friends, indent=4)
print(json_string)