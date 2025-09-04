# Validate user input exercise
# 1. username is no more than twelve character
# 2. username must not contain spaces
# 3. username must not contain digits

username = input("Enter your username: ")

if username.find(" ") != -1:
    print("Username cannot contain spaces.")
elif len(username) > 12:
    print("Username cannot be more than 12 characters.")
elif not username.isalpha():
    print("Username cannot contain digits.")
else:
    print(f"Your username ({username}) has been validated")