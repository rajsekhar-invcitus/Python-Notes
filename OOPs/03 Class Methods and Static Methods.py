"""
Python OOP (Corey Schafer playlist)
Video 3: Regular, Class and Static Methods
"""

# A regular method can be turned into a class method or a static
# method with a decorator: @classmethod or @staticmethod.
#
#   regular : no decorator, gets the employee (self)
#   class   : @classmethod, gets the class (cls)
#   static  : @staticmethod, gets nothing automatically


class Employee:
    def __init__(self, first):
        self.first = first

    def greet(self):              # regular method
        return "Hi, " + self.first

    @classmethod
    def class_name(cls):          # class method
        return cls.__name__

    @staticmethod
    def is_valid_pay(pay):        # static method
        return pay > 0


emp = Employee("Raj")

print(emp.greet())                   # Hi, Raj
print(Employee.class_name())         # Employee
print(Employee.is_valid_pay(20000))  # True


# ------------------------------------------------------------
# Class methods and cls
# ------------------------------------------------------------
# A regular method receives the instance as self.
# A class method receives the CLASS as cls, automatically.
# cls is a naming convention, like self. (class is a keyword,
# so it can't be used as the name.)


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
        self.pay = int(self.pay * self.raise_amount)

    @classmethod
    def setraiseamt(cls, amount):
        cls.raise_amount = amount  # changes the class variable


Employee.setraiseamt(1.05)  # cls is Employee

emp1 = Employee("Corey", "Schafer", 50000)
emp2 = Employee("Raj", "Sekhar", 20000)

print(Employee.raise_amount)  # 1.05
print(emp1.raise_amount)      # 1.05
print(emp2.raise_amount)      # 1.05

# emp1.setraiseamt(1.07) would also change it for the whole
# class, because cls is still Employee.


# ------------------------------------------------------------
# Class methods as alternative constructors
# ------------------------------------------------------------
# An alternative constructor is a class method that builds an
# instance from a different kind of input. It saves repeating
# the split step for every employee.
# Real example: datetime.date has today(), fromtimestamp() and
# fromordinal().
#
# ------------------------------------------------------------
# Static methods
# ------------------------------------------------------------
# No self or cls is passed automatically. You pass only the
# arguments it needs, like a normal function. It lives in the
# class because it is logically related to it.

import datetime


class Employee:
    numofemps = 0
    raise_amount = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = f"{first}.{last}@company.com"
        self.pay = pay
        Employee.numofemps += 1

    def fullname(self):
        return f"{self.first} {self.last}"

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount)

    @classmethod
    def set_raise_amt(cls, amount):
        cls.raise_amount = amount

    @classmethod
    def from_string(cls, emp_str):
        first, last, pay = emp_str.split("-")
        # split() gives strings, so convert pay to int,
        # otherwise apply_raise() raises TypeError.
        return cls(first, last, int(pay))

    @staticmethod
    def is_workday(day):
        # weekday(): Monday is 0, Saturday 5, Sunday 6
        if day.weekday() == 5 or day.weekday() == 6:
            return False
        return True


Employee.set_raise_amt(1.05)

new_emp_1 = Employee.from_string("John-Doe-70000")
new_emp_1.apply_raise()
print(new_emp_1.email, new_emp_1.pay)  # John.Doe@company.com 73500

my_date = datetime.date(2016, 7, 11)   # a Monday
print(f"Workday: {Employee.is_workday(my_date)}")  # Workday: True
