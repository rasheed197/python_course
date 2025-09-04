# property - Decorator used to define a method as a property (it can be accessed like an attribute)
#            Benefit: Add additional logic when read, write, ar delete attributes
#            Gives you getter, setter, and deleter method.

class Rectangle:
    def __init__(self, width, height):
        self._width = width # '_' implies that the attribute is private and should not be accessed directly outside of the class
        self._height = height # '_' implies that the attribute is private and should not be accessed directly outside of the class
    
    @property
    def width(self): # getter method
        return f"{self._width:.1f}cm²"
    
    @property
    def height(self): # getter method
        return f"{self._height:.1f}cm²"
    
    @width.setter
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
        else: 
            print("width must be greater than zero")
            
    @width.setter
    def width(self, new_width): # setter method
        if new_width > 0:
            self._width = new_width
        else: 
            print("width must be greater than zero")
            
    @height.setter
    def height(self, new_height): # setter method
        if new_height > 0:
            self._height = new_height
        else: 
            print("height must be greater than zero")
            
    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted")
        
    @height.deleter
    def height(self):
        del self._height
        print("Height has been deleted")
    
rectangle = Rectangle(3, 4)

rectangle.width = 7
rectangle.height = 8

print(rectangle.width)
print(rectangle.height)

del rectangle.width
del rectangle.height