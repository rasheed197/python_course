# module - a file containing code you want to include in your program
#          use 'import' to include a module (built-in or your own)
#          useful to break up a large program into reusable separate files

# See all modules in python standard library
# print(help("modules"))

# See all variables and function found within a module e.g the math module
# print(help("math"))

# Include a module
import math
print(math.pi)

# Include a module using alias
import math as m
print(m.pi)

# import all method and variable from a module (NOT RECOMMENDED)
from math import *
print(pi)

# Import a specic method or variable from a module (NOT RECOMMENDED)
# can lead to naming conflict
from math import pi
print(pi)

# import user module e.g exam_module.py
import example_module as example

my_pi = example.pi
print("my_pi: ", my_pi)

my_square = example.square(7)
print(my_square)

my_cube = example.cube(3)
print(my_cube)