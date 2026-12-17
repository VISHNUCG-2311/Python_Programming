class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

student1 = Student("Arun", 22)

student1.display()

# OUTPUT:
# Name: Arun
# Age: 22
