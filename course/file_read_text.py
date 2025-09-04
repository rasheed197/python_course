# Python reading files (.txt, .json, .csv)

# Relative file path
file_path = "output.txt"

# Absolute file path
# file_path = "C:/Users/HP/Desktop/test.txt"

try:
    with open(file_path, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found") 
except PermissionError:
    print("You do not have permissio to read that file") 
