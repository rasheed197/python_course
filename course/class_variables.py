# class variables - Shared among all instance of a class
#                   Defined outside the constructor
#                   Allow you tO share data among all ojects created from that class

class Student:
    
    class_year = 2024 # class variables
    num_student = 0 # class variables
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.num_student += 1 # modify class variable
        
student1 = Student("Spongebob", 30)
student2 = Student("Patrick", 35)

print(Student.num_student) # accessing class variables

print(f"My graduating class of {Student.class_year} has {Student.num_student} students")

print(student1.name)
print(student1.age)
print(Student.class_year) # accessing class variables

print()

print(student2.name)
print(student2.age)
print(Student.class_year) # accessing class variables
