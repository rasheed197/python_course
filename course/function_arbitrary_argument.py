# arbitrary arguments: *args    - alloows you to pass multiple non-key arguments
#                                 the non-key arguments are stored in a tuple
#                      **kwargs - aloows you to pass multuple keyword-arguments
#                                 the keyword-arguments are stored in a dictionary
#                                 * unpacking operator

def add(*args):
    total = 0
    for arg in args:
        total += arg
    return total

print(add(3, 5, 7, 9))


def print_address(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_address(street="123 Fake St.", 
              city="Alimosho", 
              state="Lagos", 
              zip="100278")
