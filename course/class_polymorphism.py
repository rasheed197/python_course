# Polymorphism - Greek word that means to "have many forms and faces"
#                Poly = Many
#                Morphe = Form

#                TWO WAYS TO ACHIEVE THE POLYMORPHISM
#                1. Inheritance   = An object could be treated of the same type as a parent class
#                2. "Duck typing" = Object must have necessary attributes/methods

from abc import ABC, abstractmethod

class Shape:
    
    @abstractmethod
    def area(self):
        pass

class Circle(Shape): # circle has two forms "it is a Circle and a Shape"
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14 * self.radius**2
class Square(Shape):# square has two forms "it is a Square and a Shape"
    def __init__(self, side):
        self.width = side
    
    def area(self):
        return self.width * self.width

class Triangle(Shape): # triangle has two forms "it is a Triangle and a Shape"
    def __init__(self, base, height):
        self.base = base
        self.height = height
    
    def area(self):
        return 1/2 * (self.base * self.height)
    
class Pizza(Circle): # pizza has three forms "it is a Pizza, Circle and a Shape"
    def __init__(self, topping, radius):
        super().__init__(radius)
        self.topping = topping
        self.radius = radius

shapes = [Circle(4), Square(5), Triangle(6, 7), Pizza("pepperoni", 15)]

for shape in shapes:
    print(f"{shape.area()}cm²")
