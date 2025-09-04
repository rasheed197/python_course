# variable scope          - whera variable is visible and accessible
# scope resolution order  - (LEGB) Local -> Enclosed -> Global -> Built-in

# --------------------------------------------------------------------------------------

# Local scope
def func1():
    x = 1 # local to func1
    print(x)
    
def func2():
    x = 2 # local to func1
    print(x)
    
func1()
func2()

# --------------------------------------------------------------------------------------

# Enclosed scope
def func1():
    x = 1 # local to func1, but enclosed to func2
    def func2():
        # x = 5 # local to func2
        print(x)
    func2()
    
func1()

# --------------------------------------------------------------------------------------

# Global scope
def func1():
    # x = 5 # local to func1
    print(x)
    
def func2():
    # x = 8 # local to func2
    print(x)
    
x = 1 # global   
func1()
func2()

# --------------------------------------------------------------------------------------

# Built-in
from math import pi # built-in
def func1():
    print(pi)

# pi = "hello" # global
func1()

# --------------------------------------------------------------------------------------
