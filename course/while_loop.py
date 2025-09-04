# while loop - execute some code WHILE some condition remains True



print("Example 1")
food = input("Enter a food you like (q to quit): ")

while not food == "q":
    print(f"You like {food}")
    food = input("Enter another food you like (q to quit): ")
print("bye")
print()

# ------------------------------------------------------------------------------

print("Example 2")
num = int(input("Enter a number between 1 - 10: "))

while num < 1 or num > 10:
    print(f"{num} is not valid")
    num = int(input("Enter a number between 1 - 10: "))
    
print(f"Your number is {num}")

# ------------------------------------------------------------------------------

