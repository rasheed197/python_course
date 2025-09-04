# string - a series of text

# See a full list of string methods
print(help(str))

name = input("Enter your full name: ")

# The len() method returns the number of characters in the string. It returns an integer
print(len(name))

# --------------------------------------------------------------------------------------------------------------------------------------

# The find() method returns the position of the first ocurrence of 
# a character or word in a string. 
# If no match is found it will return -1.
print(name.find("a"))

# --------------------------------------------------------------------------------------------------------------------------------------

# The rfind() method returns the position of the last ocurrence of 
# a character or word in a string. rfind -> reverse find.
# If no match is found it will return -1.
print(name.rfind("a"))

# --------------------------------------------------------------------------------------------------------------------------------------

# The capitalize() method capitalize the first letter of the first word in the string
print(name.capitalize())

# --------------------------------------------------------------------------------------------------------------------------------------

# The title() method return a version of the string where each word is titlecased.
print(name.title())

# --------------------------------------------------------------------------------------------------------------------------------------

# The upper() method converts all letter in the string to upper case
print(name.upper())

# --------------------------------------------------------------------------------------------------------------------------------------

# The lower() method converts all letter in the string to lower case
print(name.lower())

# --------------------------------------------------------------------------------------------------------------------------------------

# The isdigit() method returns Ture if the string contains only digits else False
print(name.isdigit())

# --------------------------------------------------------------------------------------------------------------------------------------

# The isdigit() method returns Ture if the string contains only alphabets else False
print(name.isalpha())

# --------------------------------------------------------------------------------------------------------------------------------------

# The count() method returns the number of time a charcter or word appear in a string
print(name.count("boy"))

# --------------------------------------------------------------------------------------------------------------------------------------

# The replace() method replaces a character or word with another characer or word
print(name.replace(" ", "-"))

# --------------------------------------------------------------------------------------------------------------------------------------

# join() method is used to concatenateelement of an iterable into a single string
# Syntax - sepator_string.join(iterable)
print("-".join(["apple", "banana", "melon"])) # apple-banana-melon

# --------------------------------------------------------------------------------------------------------------------------------------