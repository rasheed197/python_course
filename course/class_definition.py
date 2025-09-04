# object - A 'bundle' of related attributes (variables) and methods (functions)
#          Example. phone, cup, book
#          You need a "class" to create many objects

# class - (blueprint) used to design the structure and layout of an object
# self  - refers to the object we are currently working with.

class Car:
    def __init__(self, model, year, color, for_sale): # constructor method to define attribute
        self.model = model # assign the attribute to the object
        self.year = year # assign the attribute to the object
        self.color = color # assign the attribute to the object
        self.for_sale = for_sale # assign the attribute to the object
    
    def drive(self):
        print(f"You drive the {self.color} {self.model}")
        
    def stop(self):
        print(f"You stop the {self.color} {self.model}")
        
    def describe(self):
        print(f"{self.year} {self.color} {self.model}")
        

# create an object
car1 = Car("Mustang", 2024, "red", False)
car2 = Car("Corvette", 2025, "blue", True)
print(car1.model)
print(car1.year)
print(car1.color)
print(car1.for_sale)
car1.drive()
car1.stop()
car1.describe()

print()

print(car2.model)
print(car2.year)
print(car2.color)
print(car2.for_sale)
car2.drive()
car2.stop()
car2.describe()
