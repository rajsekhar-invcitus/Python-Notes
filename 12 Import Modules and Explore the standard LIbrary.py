# import my_module as mm
from my_module import find_index, test

# Since we are only importing only one function from 
# The module we dont have accesss to any of the other things present in there
courses = ["History", "Math", "Physics", "CompSci"]
index = find_index(courses, "Math")
print(index)
print(test)

# System Module
import sys
print(sys.path)

# Random Module
import random
random_courses = random.choice(courses)
print(random_courses)

# Math Module
import math
rads = math.radians(90)
print(math.sin(rads))
# This works on for mac users as math is not a built in file in python there
# print("Math Module: ", math.__file__, sep= "\n")

# Datetime, Calendar module
import datetime, calendar
today = datetime.date.today()
print(today, "Datetime , Calendar", datetime.__file__, calendar.__file__, sep = "\n")

# Os Module : This gives us access to the underlying operating system
import os
# This gives us the current working directory
print("Os Module")
print(os.getcwd())
print(os.__file__)

# Easter egg: opens an xkcd comic in the browser
import antigravity 
# opens up a webcomic in our browser