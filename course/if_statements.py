# if statement - do some code only if come conditions are True. Else, do
#                something else

# Integer
age = int(input("Enter your age: "))

if age >= 100:
    print("You are too old to sign up.")
elif age >= 18:
    print("You are now signed up!")
elif age < 0:
    print("You haven't been born yet.")
else:
    print("You must me 18+ to sign up.")
    
    
# Boolean condition
for_sale = True

if for_sale:
    print("This item is for sale.")
else:
    print("This item is NOT for sale.")