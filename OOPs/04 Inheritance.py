"""
Python OOP (Corey Schafer playlist)
Video 4: Inheritance, Creating Subclasses
"""

# A subclass inherits attributes and methods from its parent class.
# Write the parent's name in parentheses:
#       class Developer(Employee):
#
# Developer and Manager start out behaving exactly like Employee,
# including __init__. Later they can add or override things.


class Employee:  # parent class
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


class Developer(Employee):  # subclass
    pass  # nothing of its own yet


class Manager(Employee):  # subclass
    pass


# Same arguments as before: Employee's __init__ is used.
dev1 = Developer("Corey", "Schafer", 50000)
dev2 = Developer("Raj", "Sekhar", 20000)

print(dev1.email)  # Corey.Schafer@company.com
print(dev2.email)  # Raj.Sekhar@company.com


# ------------------------------------------------------------
# Method Resolution Order (MRO)
# ------------------------------------------------------------
# Developer has no __init__ so far, so Python walks the chain:
#       Developer -> Employee -> object
# and uses the first one it finds. object is the built-in base
# class of every class. The search for any method or class
# attribute follows the same order.
#
# help(Developer) shows the MRO and what is inherited.
# Call help(Developer) on its own: print(help(Developer)) also
# prints None, because help() returns None.
print([c.__name__ for c in Developer.__mro__])

# Inherited apply_raise: 4%
print("Before amount raised:", dev1.pay)   # 50000
dev1.apply_raise()
print("After amount raised:", dev1.pay)    # 52000


# ------------------------------------------------------------
# Changing only the subclass, and super().__init__
# ------------------------------------------------------------
# A class variable set on a subclass does NOT change the parent.
# super().__init__ lets Employee set first, last, email and pay
# on the new object, so we don't copy that code (DRY).


class Developer(Employee):
    raise_amount = 1.10

    def __init__(self, first, last, pay, prlang):
        super().__init__(first, last, pay)
        # Also works: Employee.__init__(self, first, last, pay)
        self.prlang = prlang


# super() is the more maintainable choice. It follows the MRO,
# so it is also what multiple inheritance normally uses when the
# classes are designed to cooperate.

print(f"Employee: {Employee.raise_amount}")    # 1.04
print(f"Developer: {Developer.raise_amount}")  # 1.1


class Manager(Employee):
    def __init__(self, first, last, pay, employees=None):
        super().__init__(first, last, pay)
        # None instead of [] as the default, so that managers
        # don't end up sharing one list.
        if employees is None:
            self.employees = []
        else:
            self.employees = employees

    def add_emp(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def remove_emp(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_emps(self):
        for emp in self.employees:
            print("-->", emp.fullname())


dev1 = Developer("Corey", "Schafer", 50000, "Python")
dev2 = Developer("Raj", "Sekhar", 20000, "Java")

mngr1 = Manager("Sue", "Smith", 90000, [dev1])
print(mngr1.email)      # Sue.Smith@company.com
mngr1.add_emp(dev2)
mngr1.remove_emp(dev1)
mngr1.print_emps()      # --> Raj Sekhar


# ------------------------------------------------------------
# isinstance() and issubclass(): both return True or False
# ------------------------------------------------------------
print(isinstance(mngr1, Manager))        # True
print(isinstance(mngr1, Employee))       # True (via inheritance)
print(isinstance(mngr1, Developer))      # False
print(issubclass(Developer, Employee))   # True
print(issubclass(Manager, Developer))    # False


# ------------------------------------------------------------
# Real-world example
# ------------------------------------------------------------
# In the Werkzeug library, HTTPException is a subclass of
# Exception. BadRequest is a subclass of HTTPException: it
# inherits its behaviour and changes only what differs, such as
# the status code (400) and the description.
