# string indexing - The [] can be used as an indexing operator
#                   Indexing means accessing elements of a sequence using [].
#                   Syntax -> [start: end: step]

credit_number = "9367-4450-3179-7641"

formatted_card = credit_number.replace("-", "")
print(formatted_card) # 9367445031797641

# access the first digit in our credit card
print(formatted_card[0]) # 9

# access the fifth digit of our credit card
print(formatted_card[4]) # 4

# access the first four digit of our credit card
print(formatted_card[ : 4]) # 9367

# access the fift to eight digit of our credit card
print(formatted_card[5 : 9]) # 4503

# access the last four digit of our credit card
print(f"XXXX-XXXX-XXXX-{credit_number[-4:]}") # 7641

# Negative Index
# --------------
# access the last digit of our credit card
print(formatted_card[-1]) # 1

# access the second to the last digit of our credit card
print(formatted_card[-2]) # 4

# Using the 'step' property
# -------------------------
# By default the slicing operator takes one step at a time

# access all digits taking 3 steps at a time
print(formatted_card[::3]) # 975171

# access all digits in reverse
print(credit_number[::-1]) # 1467-9713-0544-7639

