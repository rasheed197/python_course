#  Python weiting files (.txt, .json. .csv)

# mode 
# w     - create and write (will overwrite file if file already exists)
# x     - create and write (will raise an error if file already exists)
# a     - append to file ()

import json

# Relative file path
file_path = "output.json"

# Absolute file path
# file_path = "C:/Users/HP/Desktop/test.json"

employees = {
    "name": "Spongebob",
    "age": 30,
    "job": "cook"
}

with open(file=file_path, mode='w') as file:
    json.dump(employees, file, indent=4) # convert JSON to string
    print(f"JSON file {file_path} was created")

