'''
LEGB 
Local, Enclosing, Global, Built-in
'''
# Variable Scope: Determines from
# where the variables can be accessed inside a program
# Local : variables defined inside a function
# Eenclosing : local 
# Global : defined at the top level of the module or
# explicitly declare a variable global using "global" keyword
# Built-in: Pre assigned in python


# Local: A variable created inside a function exists only inside that function.
def greet():
    message = "Hello"      # Local variable
    print(message)

greet()                    # Hello
# print(message)           # NameError: 'message' is not defined



# Global: A variable defined atthe top level of the file is visible everywhere
x = "global"               # Global variable

def show():
    print(x)               # Not local, not enclosing, found in global

show()                     # global
print(x)                   # global



# Enclosing: A variable in the outer function is visible to the inner (nested) function.
def outer():
    x = "enclosing"        # Enclosing variable

    def inner():
        print(x)           # Not local, so Python looks in the enclosing scope

    inner()

outer()                    # enclosing




# Built-ins: Names Python already provides, such as len, print, max and sum.
import builtins
print(dir(builtins))




# Shadowing a built-in common mistake
# def min():
#     pass
# m = min(5, 1, 4, 2, 3)
# print(m) #TypeError: min() takes 0 positional arguments but 1 was given
def my_min():
    pass
m = min(5, 1, 4, 2, 3)
print(m) # prints the minimum out of the above


# Using the global keyword
count = 0
def increment():
    global count           # Tells Python: use the global one
    count += 2
increment()
print(count)


# non local keyword
def counter():
    n = 0                  # Enclosing
    def add():
        nonlocal n         # Use the enclosing n
        n += 1
        return n
    return add
c = counter()
print(c())                 # 1
print(c())                 # 2
print(c())                 # 3


x = 10
# Unbound local error
# def broken():
#     print(x)               # UnboundLocalError
#     x = 20                 # Because of this line, x is local for the WHOLE function

# broken()
def broken():
    global x
    print(x)               # UnboundLocalError
    x = 20                 # Because of this line, x is local for the WHOLE function
broken()


'''
Loops and if Blocks Do NOT Create Scope
This differs from C, C++ and Java, where variables declared in a block die at the block's end
'''