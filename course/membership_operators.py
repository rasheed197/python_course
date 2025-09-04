# Membership operators - used to test whether a value or variable is found in a sequence
#                        (string, list, tuble, set, or dictionary)
#                        1. in
#                        2. not in

# Example 1 - string
word = "APPLE"

letter = input("Guess a letter in the secret word: ").upper()

if letter in word:
    print(f"There is a {letter}")
else:
    print(f"{letter} was not found")
    
# Example 2 - set
students = {"Spongebob", "Patrick", "Sandy"}
student = input("Enter the name of a student: ")

if student not in students:
    print(f"{student} was not found")
else:
    print(f"{student} is a student")
    
# Example 3 - dictionary
grades = {"Spongebob": "A", 
          "Patrick": "B", 
          "Sandy": "C", 
          "Sqidward": "D"}

student = input("Enter the name of a student: ")

if student in grades:
    print(f"{student}'s grade is {grades.get('student')}")
else:
    print(f"{student} was not found")