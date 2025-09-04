# dictionary is a collection of {key:value} pairs ordered and changeable. NO duplicates

capitals = {"USA": "Washington D.C.", 
            "India": "New Delhi",
            "China": "Beijing",
            "Russia": "Moscow"}

# See all the attributes and methods of a dictionary
# print(dir(capitals)) 

# See a detailed description of the methods and attributes of a dictionary
# help(capitals) 

# access the dictionary value
print(capitals.get("USA"))

# using get() in an if statement
if capitals.get("USA"):
    print("The capital exists")
else: 
    print("The capital does not exist")

# update a dictionary 
capitals.update({"Germany": "Berlin"})
print(capitals)

# remove a key value pair
capitals.pop("Germany")
print(capitals)

# remove the last key value pair
capitals.popitem()
print(capitals)

# get all the keys of a dictionary
keys = capitals.keys() # this will return an object that resembles a list
print(keys)

# get all the keys using for loop
for key in capitals.keys():
    print(key)
    
# get all the values of a dictionary
keys = capitals.values() # this will return an object that resembles a list
print(keys)

# get all the values using for loop
for key in capitals.values():
    print(key)
    
# Get all the keys and values of a dictionary
items = capitals.items() # this will return an object that resembles a 2D list of tuples
print(items)

# Get all the keys and values of a dictionary using for loop
for key, value in capitals.items():
    print(f"{key}: {value}")

# clear a dictionary
capitals.clear()
print(capitals)