# for loop - execute a block of code a fixed number of times.
#            You can iterate over a range, string, sequence, etc.

print("Count to 10")
for x in range(1, 11):
    print(x, end=" ") 
    print()
    
print("Count to 10, moving two steps")
for x in range(1, 11, 2):
    print(x, end=" ") 

print()
    
print("Count down from 10")
for x in reversed(range(1, 11)): # OR range(1, 11, -1)
    print(x, end=" ") 

print()
    
print("HAPPY NEW YEAR!")

print("Loop through strings")
name = "rasheed"
for x in name:
    print(x, end=" ")

print()
