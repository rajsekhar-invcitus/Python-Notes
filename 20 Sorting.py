# 20 - Sorting Lists, Tuples, and Objects
from operator import attrgetter

# ---------- Lists ----------
li = [9, 1, 8, 2, 7, 3, 6, 4, 5]

# sorted() returns a NEW sorted list; li is unchanged
s_li = sorted(li)
print("Original List:\t", li)
print("Sorted List:\t", s_li)

# li.sort() sorts the SAME list in place and returns None,
# so don't write: x = li.sort()
li.sort()
print("After li.sort():", li)

# Reverse order (works with both sorted() and .sort())
print("Reversed:\t", sorted(li, reverse=True))

# ---------- Tuples ----------
# Tuples have no .sort(); sorted() works and returns a list
tup = (9, 1, 8, 2, 7)
print("Sorted Tuple:\t", sorted(tup))

# ---------- Dictionaries ----------
# sorted() on a dict returns a list of its KEYS, in order
di = {"name": "Corey", "job": "programming", "age": None, "os": "Mac"}
print("Sorted Keys:\t", sorted(di))

# ---------- The key argument ----------
# key is a function applied to each item before comparing
nums = [-6, -5, -4, 1, 2, 3]
print("By abs value:\t", sorted(nums, key=abs))


# ---------- Objects ----------
class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def __repr__(self):
        return f"({self.name}, {self.age}, ${self.salary})"


e1 = Employee("Carl", 37, 70000)
e2 = Employee("Sarah", 29, 80000)
e3 = Employee("John", 43, 90000)
employees = [e1, e2, e3]

# sorted(employees) alone raises TypeError: Python doesn't know
# how to compare two Employee objects, so we must give a key.


# Way 1: a normal function
def by_name(emp):
    return emp.name


print("By name:\t", sorted(employees, key=by_name))

# Way 2: a lambda (small anonymous function, defined on the spot)
print("By age:\t\t", sorted(employees, key=lambda e: e.age))

# Way 3: attrgetter
print("By salary:\t", sorted(employees, key=attrgetter("salary")))
