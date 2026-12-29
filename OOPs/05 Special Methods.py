"""
Python OOP (Corey Schafer playlist)
Video 5: Special (Magic/Dunder) Methods
"""

import datetime

# Special methods let our objects work with Python's built-in
# behaviour, such as print(), + and len(). This includes
# operator overloading.
#
# "Dunder" = Double UNDERscore on both sides, e.g. __init__.
#
# + already depends on the type of object:
print(1 + 2)          # 3   (adds)
print("1" + "2")      # 12  (joins)
print(int.__add__(1, 2))      # what 1 + 2 uses
print(str.__add__("1", "2"))  # what "1" + "2" uses


class Employee:
    numofemps = 0
    raise_amount = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = f"{first}.{last}@email.com"
        self.pay = pay
        Employee.numofemps += 1

    def fullname(self):
        return f"{self.first} {self.last}"

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount)

    # For developers: unambiguous, used in debugging and logging.
    # !r adds the quotes to strings. pay has none, so it stays
    # a number if the line is used to recreate the object.
    def __repr__(self):
        return f"Employee({self.first!r}, {self.last!r}, {self.pay})"

    # For users: readable.
    def __str__(self):
        return f"{self.fullname()} - {self.email}"

    def __add__(self, other):
        """Add the pay of two employees."""
        if not isinstance(other, Employee):
            return NotImplemented  # let Python raise TypeError
        return self.pay + other.pay

    def __len__(self):
        """Number of characters in the full name."""
        return len(self.fullname())


emp1 = Employee("Corey", "Schafer", 50000)
emp2 = Employee("Raj", "Sekhar", 20000)

# Without __repr__ and __str__, print(emp1) shows something like
# <__main__.Employee object at 0x00000132E8FAF490>
# (the class name and the object's memory address).

# print() uses __str__. If there is no __str__, it uses __repr__.
print(emp1)
print(str(emp1))      # same as emp1.__str__()
print(repr(emp1))     # same as emp1.__repr__()

# Without __add__, emp1 + emp2 raises TypeError.
# self is the object on the left, other is on the right.
print(emp1 + emp2)    # 70000
print(len(emp1))      # 13


# ------------------------------------------------------------
# Real example: the datetime module
# ------------------------------------------------------------
# timedelta.__add__ checks isinstance(other, timedelta), adds
# days, seconds and microseconds, and otherwise returns
# NotImplemented.

dt = datetime.datetime(2010, 1, 1)
print(repr(dt))   # datetime.datetime(2010, 1, 1, 0, 0)
dt = datetime.datetime(2010, 1, 1, tzinfo=datetime.timezone.utc)
print(repr(dt))   # ...tzinfo=datetime.timezone.utc)

# date.__repr__ is built with old-style % formatting:
#   "%s.%s(%d, %d, %d)" % (module, class_name, year, month, day)
#   %s inserts text, %d inserts a whole number,
#   %04d pads a number with zeros to 4 digits.
print("%04d-%02d-%02d" % (2026, 1, 5))   # 2026-01-05

# In the date class:  __str__ = isoformat
# This gives the same function a second name, so str() on a
# date returns the ISO format.
print(str(datetime.date(2026, 1, 5)))    # 2026-01-05


# ------------------------------------------------------------
# Getting help on dunder methods
# ------------------------------------------------------------
# help() DOES work on them, if you say which class they're on:
#   help(int.__add__)
#   help(str.__len__)
#   help(Employee.__add__)     # shows our docstring
# help(__add__) alone raises NameError.
#
# help("SPECIALMETHODS")   Python's topic on all of them
#                          (needs the Python docs data)
# dir(int)                 lists a type's methods
#
# Official docs:
# https://docs.python.org/3/reference/datamodel.html#special-method-names
