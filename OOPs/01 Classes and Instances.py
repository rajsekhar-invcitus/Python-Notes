"""
Python OOP (Corey Schafer playlist)
Video 1: Classes and Instances
"""

# ============================================================
# QUICK RECAP (read this first)
# ============================================================
# CLASS: a blueprint that says what data an object holds and
#   what it can do.            class Employee: ...
#
# OBJECT: an actual thing in memory, with its own data.
#
# INSTANCE: an object made from a particular class.
#   emp = Employee("Raj")  ->  emp is an object, and an
#   instance of Employee. Same thing, two words: "instance"
#   says which class it is from.
#
# CONSTRUCTOR (__init__): runs automatically when an instance is
#   created and sets its starting data.
#
#   It runs EVERY time an instance is created and sets the
#   self.___ values (instance variables) for that employee.
#       emp1 = Employee("Corey")   # runs, self is emp1
#       emp2 = Employee("Raj")     # runs again, self is emp2
#   emp1.first and emp2.first have the same name but hold
#   separate values.
#
#   Why use it: every object starts out complete.
#   Without it (easy to forget a line, fails later):
#       emp = Employee()
#       emp.first = "Raj"
#       emp.pay = 20000
#   With it (one line):
#       emp = Employee("Raj", "Sekhar", 20000)
#   Less repeated code, a TypeError right away if a required
#   value is missing, and it can build other values such as
#   email from first and last.
#
# SELF: the object written before the dot when you call a method.
#   emp1.fullname()  ->  inside fullname, self is emp1
#   emp2.fullname()  ->  inside fullname, self is emp2
#   Python passes that object in as the first argument, so
#   emp1.fullname() means Employee.fullname(emp1).
#   In __init__, self is the new object being set up.
#   Why: all instances share the same method code, so the method
#   needs to know whose data to use.
#   Use: self.first = first   (store data on the object)
#        self.first           (read it later)
#        self.fullname()      (call another method)
#   self is a naming convention, not a keyword.
#
# All of it in one example:
#
#   class Employee:                    # class
#       def __init__(self, first):     # constructor
#           self.first = first         # instance variable
#
#       def greet(self):               # method
#           return "Hi, " + self.first
#
#   emp = Employee("Raj")              # instance (object)
#   emp.greet()                        # Employee.greet(emp)
# ============================================================


# ------------------------------------------------------------
# 1. What is a class?
# ------------------------------------------------------------
# A class is a blueprint for creating objects.
#
# Example: a company stores these details for every employee:
# name, age, gender, father's name, mother's name,
# qualifications and skills.
# These details are the ATTRIBUTES of an employee.
#
# Instead of writing out the structure by hand each time, we make
# one blueprint and fill it in whenever a new employee joins.
# This matters most when there is a large amount of data.


class Employee:
    def __init__(self, name, age, gender, father_name,
                 mother_name, qualifications, skills):
        # __init__ runs automatically when a new object is created.
        # self refers to the object being created.
        self.name = name
        self.age = age
        self.gender = gender
        self.father_name = father_name
        self.mother_name = mother_name
        self.qualifications = qualifications
        self.skills = skills


# ------------------------------------------------------------
# 2. Instances
# ------------------------------------------------------------
# An instance is one object made from the class.
# Each instance holds its own data (sample values below).

emp_1 = Employee("Asha", 24, "Female", "Ramesh", "Sunita",
                 ["B.Tech"], ["Python", "SQL"])
emp_2 = Employee("Ravi", 27, "Male", "Suresh", "Meena",
                 ["BCA", "MCA"], ["Java"])

print(emp_1.name, emp_1.skills)   # Asha ['Python', 'SQL']
print(emp_2.name, emp_2.skills)   # Ravi ['Java']


# ------------------------------------------------------------
# 3. The __init__ method (constructor)
# ------------------------------------------------------------
# __init__ is usually called the constructor. Strictly, it is the
# initializer: Python creates the object first, then __init__
# sets up its starting data.
#
# It runs automatically each time you make an instance:
#     emp_1 = Employee(...)   # calls __init__ for emp_1
#
# It does NOT make a class importable. Don't confuse it with:
#
#   __init__ method : written inside a class, sets up an object
#   __init__.py     : a file inside a folder, marks that folder
#                     as a package
#
# A class in a .py file can be imported without either of them.


# ------------------------------------------------------------
# 4. Methods and self
# ------------------------------------------------------------


class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = f"{first}.{last}@company.com"
        self.pay = pay

    def fullname(self):
        return f"{self.first} {self.last}"


emp1 = Employee("Corey", "Schafer", 50000)
emp2 = Employee("Raj", "Sekhar", 20000)

print(emp1.email)
print(emp2.email)

# Called on an instance: Python passes emp2 as self for us.
print(emp2.fullname())

# Called on the class: we pass the instance ourselves.
print(Employee.fullname(emp1))

# Error 1: called on the class without an instance.
#   Employee.fullname()
#   TypeError: missing 1 required positional argument: 'self'
#
# Error 2: self left out of the definition, then called on an
# instance.
#   def fullname():  ...
#   emp1.fullname()
#   TypeError: takes 0 positional arguments but 1 was given


# ------------------------------------------------------------
# 5. self and inheritance (preview)
# ------------------------------------------------------------
# In a child class, self is the child object, even while code
# written in the parent is running.


class Employee:
    def role(self):
        return "Employee"

    def describe(self):
        return "I am a " + self.role()


class Developer(Employee):
    # Method overriding: replaces the parent's role()
    def role(self):
        return "Developer"


dev = Developer()
print(dev.describe())   # I am a Developer
