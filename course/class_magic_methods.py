# Magic methods - Also known as 'Dunder Methods' (double underscore) __init__, __str__, __eq__
#                 They are automatically called by many of python's built-in operations.
#                 They allow developers to define or customize the behavior of objects

# __str__       - Returns a spring representation of the object when we print it directly to the console
#                 Example print(book1) as in the example below

# __eq__        - Compare if two objects are equal

class Book:
    def __init__(self, title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages
        
    def __str__(self): # 
        return f"'{self.title}' by {self.author}"
    
    def __eq__(self, other): # 'self' refers to the current object, while 'other' refers to other objects
        return self.title == other.title and self.author == other.author
    
    def __lt__(self, other): # 'self' refers to the current object, while 'other' refers to other objects
        return self.num_pages < other.num_pages
    
    def __add__(self, other): # 'self' refers to the current object, while 'other' refers to other objects
        return self.num_pages + other.num_pages
    
    def __contains__(self, keyword): # 'self' refers to the current object, while 'other' refers to other objects
        return keyword in self.title or keyword in self.author
    
    def __getitem__(self, key): # 'self' refers to the current object, while 'other' refers to other objects
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages
        else:
            return f"Key '{key}' not found"
        

book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
book2 = Book("Harry Potter and the Philosopher Stone", "J.k. Rowling", 223)
book3 = Book("The Lion, the Witch and the Wardrobe", "C.S. Lewis", 172)
book4 = Book("The Lion, the Witch and the Wardrobe", "C.S. Lewis", 172)

print(book1) # __str__
print(book2) # __str__
print(book3) # __str__

print(book3 == book4) # __eq__
print(book2 < book1) # __lt__
print(book2 > book1) # __gt__

print(book3 + book4) # __add__

print("Lion" in book3) # __contains__

print(book2['title']) # __getitem__
print(book1['author']) # __getitem__
print(book3['num_pages']) # __getitem__
print(book3['audio']) # __getitem__

# print(help(dir()))
