# Tuple () - is a collection that is ordered and immutable, Duplicates OK, FASTER.

fruits = ("apple", "banana", "apple", "grape", "coconut", "pineapple", "coconut")

# See all the attributes and methods of a tuple
# print(dir(fruits)) 

# See a detailed description of the methods and attributes of a tuple
# help(fruits) 

print(fruits[0]) # get the first element
print(fruits[3]) # get the third element
print(fruits[-1]) # get the last element
print(fruits[1:6]) # get a list of the second to fifth element
print(fruits[::3]) # get a list every of every third element
print(fruits[::-1]) # reverse the list

for fruit in fruits:
    print(fruit, end=" ")

# Get the number of elements in a tuple
print(len(fruits))

# Check if an element is present in a tuple
print("apple" in fruits) 

# get the position of an element in a tuple
print(fruits.index("grape"))

# Get the number of times an element occurrs in a tuple
print(fruits.count("apple"))
