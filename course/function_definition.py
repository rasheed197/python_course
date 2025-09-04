# function - is a block of reusable code
#            Parameters are the variables defined within the parentheses of a function definition.
#            Arguments are the actual values or variables passed to a function when it is invoked.
#            'return' statement used to end a function. and send a result back to the caller

#            (positional, keyword, default, and abitrary arguments)

#            positional arguments - passing arguments in the same order as the parameters.

# define a function 'display_invoice'
def display_invoice(username, amount, due_date): # define a function
    print(f"Hello {username}")
    print(f"Your bill of ${amount:.2f} is due: {due_date}")

display_invoice("Rasheed", 100.50, "01/02") # call the function

# # define a function 'add'
def add(x, y):
    z = x + y
    return z

print(add(5, 7)) # call the function

my_sum = add(5, 7) # call the function
print(my_sum)

# define a function create_name
def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

print(create_name("tiamiyu", "rasheed"))