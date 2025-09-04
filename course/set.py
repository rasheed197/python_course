# set {}  - is a collection that is unordered and immutable, but Add/Remove OK. NO duplicates

fruits = {"apple", "banana", "orange", "grape", "coconut", "pineapple", "watermelon"}

# See all the attributes and methods of a set
# print(dir(fruits)) 

# See a detailed description of the methods and attributes of a set
# help(fruits) 

# Get the number of elements in a set
print(len(fruits))

# Check if an element is present in a set
print("apple" in fruits) 

# Add an element to a set
fruits.add("berry")
print(fruits)

# Remove an element from a set
fruits.remove("berry")
print(fruits)

# Remove a random element from a set
fruits.pop()
print(fruits)

# Clear a set
fruits.clear()
print(fruits)
