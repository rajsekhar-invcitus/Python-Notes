"""
Python OOP (Corey Schafer playlist)
Video 2: Class Variables
"""

# A class variable is shared by all instances of a class.
# An instance variable (self.first, self.pay) belongs to one object.


class Employee:
    numofemps = 0
    raise_amount = 1.04  # class variable

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = f"{first}.{last}@company.com"
        self.pay = pay
        Employee.numofemps += 1

    def fullname(self):
        return f"{self.first} {self.last}"

    def apply_raise(self):
        # A bare raise_amount here would raise NameError.
        # Reach it through self or through Employee.
        self.pay = int(self.pay * self.raise_amount)


print(Employee.numofemps)  # 0

emp1 = Employee("Corey", "Schafer", 50000)
emp2 = Employee("Raj", "Sekhar", 20000)

print(Employee.numofemps)  # 2

# self.raise_amount     : looks on the instance first, then the
#                         class, so an instance or a subclass
#                         can use its own rate
# Employee.raise_amount : always Employee's value

Employee.raise_amount = 1.06  # changes the class variable
emp1.raise_amount = 1.05      # new instance variable on emp1 only

emp1.apply_raise()
emp2.apply_raise()

print(Employee.raise_amount)  # 1.06
print(emp1.raise_amount)      # 1.05
print(emp2.raise_amount)      # 1.06 (found on the class)
print(emp1.fullname(), emp1.pay)  # Corey Schafer 52500
print(emp2.fullname(), emp2.pay)  # Raj Sekhar 21200

# __dict__ is a built-in attribute showing an object's own
# attributes as name: value pairs.
print(emp1.__dict__)      # includes raise_amount
print(emp2.__dict__)      # no raise_amount of its own
print(Employee.__dict__)  # class variable and methods

# ------------------------------------------------------------
# IMPORTANT: counting employees
# ------------------------------------------------------------
# Use Employee.numofemps += 1 in __init__, because there is one
# count for the whole company.
#
# self.numofemps += 1 would read the class value (0), add 1 and
# store the result on that one employee. Employee.numofemps
# would stay 0.
#
# READING works both ways: emp1.numofemps and
# Employee.numofemps find the same stored value, on the class.
# A separate copy exists only after you ASSIGN through an
# instance (like emp1.raise_amount = 1.05).
#
# Note: Employee.numofemps is "access through the class".
# It is not a "class method". Class methods and static methods
# come in the next tutorial.
