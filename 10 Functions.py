# Defining a Function
def hello_func():
    print("Hey Buddy!")
# Prints the memory location
print(hello_func)


# Function is called
# By giving it return its made powerful
def hello():
    return "Hello World!"
print(hello())


# Passing Parameters to function
# Parameters are just variables, which are passed to the function
# The Parameters of one function are by default local to that function only.
# They do not cause any changes to any other variable of the same name as them.
def func(greeting , name = "You"):
    return f"{greeting}, {name}\n Good Morning"
print(func("Hi" , name = "Raj"))
# "Hi" is the argument passed to the function
# The required arguments have to come before the Keyword arguments


"""Adv Stuff In Python"""
# *args , **kwargs  : allowing us to accept an arbitrary(no idea how many ?) 
# number of positional/keyword arguments
"""Above "Hi" is the args(positional) and name = "Raj" is the kwargs(keyword)"""
# Hi and name = "Raj" are not inherently arga or kwargs they become so for function which have them 
def student_info(*args, **kwargs):
    # here the * or ** unpacks a sequence or dictionary and passes it to the function as individual values
    # after print() * just unpacks an iterable variable
    print(args)
    print(kwargs)
student_info("Math", "Art", name = "Raj", age = 22)
courses = ["Chemistry", "Physics"]
info = {"name": "Sidhu", "age" : 19}
student_info(courses, info)
# Passing the arguments after unpacking them
student_info(*courses, **info)
# This gives us the equivalent of this "student_info("Math", "Art", name = "Raj", age = 22)"
# ** is used to unpack a dictionary 
# * is used to unpack a sequence

# E.g.
month_days = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
def is_leap(year):
    return year%4 == 0 and (year % 100 == 0 or year % 400 == 0)

def days_in_month(year, month):
    if not 1 <= month <= 12:
        return "Invalid Month"

    if month == 2 and is_leap(year):
        return 29
    
    return month_days[month - 1]
print(days_in_month(2017, 2))