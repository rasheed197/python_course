# List [] - is a collection that is ordered and changeable. Duplicates OK.

fruits = ["apple", "banana", "apple", "grape", "coconut", "pineapple", "coconut"]

print(fruits[0]) # get the first element
print(fruits[2]) # get the third element
print(fruits[-1]) # get the last element
print(fruits[1:6]) # get a list of the second to fifth element
print(fruits[::3]) # get a list every of every third element
print(fruits[::-1]) # reverse the list

# Change the element of a list using index
fruits[3] = "melon" 

for fruit in fruits:
    print(fruit, end=" ")

print()

# See all the attributes and methods of a list
# print(dir(fruits)) 

# See a detailed description of the methods and attributes of a list
# help(fruits) 

# Get the number of elements in a list
print(len(fruits))

# Check if an element is present in a list
print("apple" in fruits) 

# Add an element the end of the list
fruits.append("mango") 
print(fruits)

# Reverse a list. 
fruits.reverse()
print(fruits)

# Remove an element from a list
fruits.remove("banana") 
print(fruits)

# Add an element to a specified position in a list
fruits.insert(1, "banana") 
print(fruits)

# Sort a list in ascending order
fruits.sort()
print(fruits)

# Sort a list in descending order (First sort() the list then reverse()it)
fruits.sort()
fruits.reverse()
print(fruits)

# Get the index of a list element
print(fruits.index("coconut"))

# Get the number of times an element appears in a list
print(fruits.count("apple"))

# Clear a list
fruits.clear()
print(fruits)
