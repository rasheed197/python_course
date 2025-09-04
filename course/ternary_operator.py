# ternary operator - also called conditional expression
#                    is a one-line shortcut for the if-else statement 
#                    Syntax - X if condition else Y  
#                    Return X if condition is True else return Y

num = 6
print("Positive" if num > 0 else "Negative")

result = "Even" if num % 2 == 0 else "ODD"
print(result)

# ----------------------------------------------------------------------------------------------------------------------------------------

a = 5 
b = 7

max_num = a if a > b else b
min_num = a if a < b else b
print(f"max_num = {max_num}")
print(f"min_num = {min_num}")