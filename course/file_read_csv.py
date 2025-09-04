# Python reading files (.txt, .json, .csv)

import csv

# Relative file path
file_path = "output.csv"

# Absolute file path
# file_path = "C:/Users/HP/Desktop/test.csv"

try:
    with open(file_path, "r") as file:
        content = csv.reader(file)
        for line in content:
            print(line)
            print(line[0]) 
except FileNotFoundError:
    print("File not found") 
except PermissionError:
    print("You do not have permissio to read that file") 