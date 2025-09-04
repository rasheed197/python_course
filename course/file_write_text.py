#  Python weiting files (.txt, .json. .csv)

# mode 
# w     - create and write (will overwrite file if file already exists)
# x     - create and write (will raise an error if file already exists)
# a     - append to file (will create new file if file does not exist)

text_data = "I like pizza!"

# Relative file path
file_path = "output.txt"

# Absolute file path
# file_path = "C:/Users/HP/Desktop/test"

# --------------------------------------------------------------------------

# Write to file - w
with open(file=file_path, mode='w') as file:
    file.write(text_data)
    print(f"txt file {file_path} was created")
    
# --------------------------------------------------------------------------

# Write to file - x
try:
    with open(file=file_path, mode='x') as file:
        file.write(text_data)
        print(f"txt file {file_path} was created")
except FileExistsError:
    print("File already exists")
    
# --------------------------------------------------------------------------
    
# Append to file - a
with open(file=file_path, mode='a') as file:
    file.write("\n" + text_data)
    print(f"txt file {file_path} has been updated")
    
# --------------------------------------------------------------------------
    
# Write collection (list) to a file
employees = ['Spongebob', 'Patrick', 'Steve']

with open(file=file_path, mode='w') as file:
    for employee in employees:
        file.write(employee + "\n")
    print(f"txt file {file_path} was created")
    
