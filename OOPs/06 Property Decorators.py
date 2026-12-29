"""
Python OOP (Corey Schafer playlist)
Video 6: Property Decorators (Getters, Setters, Deleters)
"""

# ------------------------------------------------------------
# The problem
# ------------------------------------------------------------
# If __init__ does   self.email = f"{first}.{last}@email.com"
# the email is built ONCE, when the object is created, and
# stored as a fixed string. Changing emp1.first later does not
# rebuild it. __init__ does not run again.
# fullname() is right because it builds the name on every call.
#
# Turning email into a normal method would fix that, but all
# existing code would have to change emp.email to emp.email().
# @property fixes it and keeps emp.email working.


class Employee:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property  # getter: read it like an attribute, no ()
    def email(self):
        return f"{self.first}.{self.last}@email.com"

    @property
    def fullname(self):
        return f"{self.first} {self.last}"

    @fullname.setter  # runs on: emp1.fullname = "..."
    def fullname(self, name):
        # split at the first space only, so a longer last name
        # such as "van Rossum" still works
        first, last = name.split(" ", 1)
        self.first = first
        self.last = last

    @fullname.deleter  # runs on: del emp1.fullname
    def fullname(self):
        print("Delete Name!")
        self.first = None
        self.last = None


emp1 = Employee("John", "Smith")
emp1.first = "Jim"
print(emp1.email)     # Jim.Smith@email.com

emp1.fullname = "Corey Schafer"
print(emp1.first, emp1.email, emp1.fullname, sep="\n")

del emp1.fullname     # prints: Delete Name!

# first and last still exist, but hold None
print(emp1.first)     # None
print(emp1.fullname)  # None None
