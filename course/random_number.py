import random

# See all the attributes and methods of 'random'
# print(dir(random)) 

# See a detailed description of the methods and attributes of 'random'
# help(random) 

options = ("rock", "paper", "scissors")
cards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

# random integer number betwwen 1 and 20
number = random.randint(1, 20)
print(number)

# random floating point number between 0 and 1
number = random.random()
print(number)

# select a random element from a sequence
option = random.choice(options)
print(option)

# shuffle a sequence
random.shuffle(cards)
print(cards)
