# break and continue statement - are contol flow statements used within loops (for and while) 
#                                they alter the normal execution of the loop
#                                break statement terinates the innermost enclosing loop
#                                continue statement skips the rest of the current iteration of the loop and continue to the next iteration

print("break statement")
for i in range(1, 10):
    if i == 5: # Exit the loop when i is 5
        break
    print(i)
    
print("continue statement")
for i in range(1, 10):
    if i % 2 == 0: # Skip even numbers
        continue
    print(i)