# List comprehension - A concise way to create lists in python
#                      Compact and easier to read than traditional loops
#                      [expression for value in iterable if condition]

#  Using traditional loop
doubles = []
for x in range(1, 11):
    doubles.append(x * 2)
print(doubles)

# Using list comprehension

# Example 1
doubles = [x * 2 for x in range(1, 11)]
print(doubles)

# Example 2
fruits_upper = [fruit.upper() for fruit in ['banana', 'orange', 'apple', 'coconut']]
print(fruits_upper)

# Example 3
numbers = [1, -2, 3, -4, 5, -6, 7, -8]
positive_nums = [num for num in numbers if num >= 0]
print(positive_nums)
