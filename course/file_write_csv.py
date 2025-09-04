#  Python weiting files (.txt, .json. .csv)

# mode 
# w     - create and write (will overwrite file if file already exists)
# x     - create and write (will raise an error if file already exists)
# a     - append to file ()

import csv

text_data = "I like pizza!"

# Relative file path
file_path = "output.csv"

# Absolute file path
# file_path = "C:/Users/HP/Desktop/test.txt"

employees = [["Name", "Age", "Job"],
             ["Spongebob", "30", "Cook"],
             ["Patrick", "37", "Unemployed"],
             ["Sandy", "27", "Scientist"]]

with open(file_path, "w", newline="") as file:
    writer = csv.writer(file)
    for row in employees:
        writer.writerow(row)
    print(f"json file '{file_path}' was created")
