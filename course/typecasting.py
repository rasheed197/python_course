# Type casting - the process of converting a variable from one data type to another.
#                We'll make use of the following method for conversion:
#                str(), int(), float(), bool()

name = "Rasheed" # string
gender = "" # srting
age = 25 # integer
gpa = 3.2 # float
is_student = True # boolean

print(type(name)) # <class 'str'>
print(type(age)) # <class 'int'>
print(type(gpa)) # <class 'float'>
print(type(is_student)) # <class 'bool'>

# Convert float to integer
gpa = int(gpa)
print(gpa) # 3

# Convert integer to float
age = float(age)
print(age) # 25.0

# Convert float to strng
age = str(age)
print(age) # 25.0
print(type(age)) # <class 'str'>

# Conver string to boolean
name = bool(name)
gender = bool(gender)

print(name) # True
print(gender) # False

