# if __name__ == __main__: (this script can be imported OR run standalone)
#                          Functions and classes in this module can be reused
#                          without the main block of code executing

# Good practice (code is modular, 
#                helps readability, 
#                leaves no global variables, 
#                avoid uninted execution)

#                Example. library - You can a python libray e.g math for functionality
#                                   When running library directly, display a help message

# print(__name__) # __main__

def favorite_food(food):
    print(f"Your favorite food is {food}")

def main():
    print("This is name_equals_main.py")
    favorite_food("pizza")
    print("Goodbye!")
    
if __name__ == "__main__": # are we running this program directly
    main()
    