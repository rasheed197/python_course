# Variable - a reusable container for a value (string, integer, float, boolean)
#            it behaves as if it was the value it contains
#            String is a series of text
#            Integers are whole numbers
#            Float means floating point number. It is a number with a decimal portion
#            Boolean is either True or False

# Strings
first_name = "Bro"
food = "pizza"
email = "bro@fake.com"

print(first_name)
print(f"Hello {first_name}")
print(f"You like {food}")
print(f"Your email is {email}")

# Integers
age = 25
quantity = 3
num_of_students = 30

print(f"You are {age} years old")
print(f"You are buying {quantity} items")
print(f"Your class has {num_of_students} students")

# Float
price = 10.99
gpa = 3.2
distance = 5.5

print(f"The price is ${price}")
print(f"My gpa is {gpa}")
print(f"You ran {distance}km")

# Boolean
is_student = True
for_sale = False

if is_student:
    print("You are a student")
else:
    print("You are not a student")
    
if for_sale:
    print("That item is for sale")
else:
    print("That item is NOT available")

