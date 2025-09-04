# Python file detection

import os

# Relative file path
file_path = "test.txt"

# Absolute file path
# file_path = "C:/Users/HP/Desktop/test.txt"

if os.path.exists(file_path): # check if file or directory exists
    print(f"The location {file_path} exists")
    
    if os.path.isfile(file_path): # check if path is a file
        print(f"{file_path} is a file")
    elif os.path.isdir(file_path): # check if path is a directory
        print(f"{file_path} is a directory")
else:
    print("That location doesn't exist")