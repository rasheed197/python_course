# 2D collection - A collection of collections
#                 It can be a 2D list - [[], [], []]
#                 It can be a 2D tuple (FASTER) - ((), (), ())
#                 It can be a 2D set - {{}, {}, {}}
#                 It can be a list of tuple - [(), (), ()]
#                 It can be a list of set - [{}, {}, {}] etc. 


groceries = [["apple", "banana", "orange", "watermelon"],
             ["celery", "carrots", "potatoes"],
             ["chicken", "fish", "turkey"]]

# Access a specific list in the 2D list
print(groceries[0])
print(groceries[2])

# Access element of the inner list
print(groceries[0][2])
print(groceries[2][1])

# Access each element of the inner list using nested loop
for collection in groceries:
    for food in collection:
        print(food, end=" ")
    print()
