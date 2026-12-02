"""Comparision"""
# Equal : ==
# Not equal : != 
# Greater Than : >
# Greater than or equal to : >=
# Less than or equal to : <=
# Object Identity : is

#lang = input("Enter a programming language : ")
lang = "JS"
# Conditonal Statements
if lang == "Python":
    print(f"language is {lang}")
elif lang == "Java":
    print(f"Language is {lang}")
else:
    print("No match")

# There is no switch case in python
# The if_else-if_else  statements are pertty much enough and modelled for this.

"""Boolean Operations"""
# and 
# or
# not

user = "Admin"
logged_in  = True
"""and : both needs to be true"""
if user == "Admin" and logged_in:
    print("Admin Page")
else:
    print("Credentials Mismatched")

"""or : one of the conditions needs to be true"""
logged_in = False
if user == "Admin" or logged_in:
    print("Admin Page")
else:
    print("Credentials Not found")

"""not : flips the conditions value"""
if not logged_in:
    print("Please log in / sign up")
else:
    print("Welcome")


"""Object Identity"""
 # this tests wether two obejcts have the same id in the memory 
 # they maybe equal but not the same in memory
a = [1, 2, 3]
b = [1, 2, 3]
print(a is b)#False its like print(id(a) == id(b))
print(a == b)#True
"""This is because they are two different obejcts in the memory"""
# To know their id we make use of id()
print(id(a), id(b), sep = "\n")



"""False Values"""
# False
# None
# Zero of any numeric type
# Any empty sequence e.g., '', (), []
# Any empty mapping e.g., {}


condition = ["", '', (), {}, [], 0, 0.0, " ", ' ', (0, 1, 2) , {1 : "String", 2 : 0}, [2, 50, 21], 1, 3.3]
for index , element in enumerate(condition):
    # if element:
    #     print(index, element, ": Evaluated to True")
    # else:
    #     print(index, element, ": Evaluated to False")
    print(index, repr(element), "-->", bool(element))
help(repr)
help(bool)