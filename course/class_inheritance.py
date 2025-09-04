# Inheritance - Allows a class to inherit attributes and methods from another class
#               Helps with code reusability and extensibility
#               class Child(Parent)

class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True
        
    def eat(self):
        print(f"{self.name} is eating")
    
    def sleep(self):
        print(f"{self.name} is asleep")
        
class Dog(Animal):
    def speak(self):
        print("WOOF")

class Cat(Animal):
    def speak(self):
        print("MEOW")

class Mouse(Animal):
    def speak(self):
        print("SQUEEK")

dog1 = Dog("Scooby")
cat1 = Cat("Garfied")
mouse1 = Mouse("Mickey")

print(dog1.name)
print(dog1.is_alive)
dog1.eat()
dog1.sleep()
dog1.speak()

print()

print(cat1.name)
print(cat1.is_alive)
cat1.eat()
cat1.sleep()
cat1.speak()

print()

print(mouse1.name)
print(mouse1.is_alive)
mouse1.eat()
mouse1.sleep()
mouse1.speak()
 