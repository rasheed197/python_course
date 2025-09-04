# keyword arguments - An argument preceeded by an identifier
#                     helps with readability
#                     order of arguments doesn't matter

def hello(greeting, title, first, last):
    print(f"{greeting} {title}{first} {last}")

hello("Hello", first="Tiamiyu", last="Rasheed", title="Mr.")