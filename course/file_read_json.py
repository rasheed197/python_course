# Python reading files (.txt, .json, .csv)

import json

# Relative file path
file_path = "output.json"

# Absolute file path
# file_path = "C:/Users/HP/Desktop/test.json"

try:
    with open(file_path, "r") as file:
        content = json.load(file)
        print(content)
        print(content['name'])
except FileNotFoundError:
    print("File not found") 
except PermissionError:
    print("You do not have permissio to read that file") 