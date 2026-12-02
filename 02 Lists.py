# Lists have a lot more functionality than the other data types and deserve the most time in learning.
# List are mutable, ordered collections of items. 
# They can contain duplicate values and can be indexed and sliced.
# Lists are written with square brackets.
# List creation can be done using [] or list() constructor.
empty_list = []
empty_list1 = list()
courses = ["History", "Math", "Physics", "CompSci"]


# Negative indexes are used to access the elements from the end of the list.
print(courses[-1])  # Print the last element of the list
# To access a range of values in a list we can use slicing.
print(courses[0:2])  # Print the first two elements of the list
# * is used to unpack the list and print it in a single line.
print(*courses)


# len gives the length of the list.
print(len(courses))
# dir gives us all the methods we can use to manipulate the list.
print(dir(courses))
help(list.append)  # help() prints by itself, so no print() needed. No () after append, we are not calling it.


# List functions/methods.
courses.append("Art")

# insert(index, item) puts one item at that position.
courses.insert(0, "English")
# To add several items at one position, use slice assignment (insert would add them as one nested list).
courses[2:2] = ["Music", "Dance"]

# removes the first matching element from the list.
courses.remove("Math")
# removes the last element of the list and returns it.
popped = courses.pop()
print("popped : ", popped)
print(courses)


# extend() adds all the elements of another list to the end.
courses2 = ["Education", "Sports"]
courses.extend(courses2)
print(courses)


# reverse() reverses the list in place.
courses.reverse()
print("Reversed : ", courses)

# sort() sorts the list in ascending order.
nums = [1, 5, 2, 4, 3, 9, 8, 6, 7]
sorted_nums = sorted(nums)  # sorted() returns a new list and does not change the original list.
print("Sorted : ", sorted_nums)
nums.sort(reverse=True)  # reverse=True sorts in descending order, in place.
print("RSort : ", nums)


"""
max(nums) : gives the maximum value in the list.
min(nums) : gives the minimum value in the list.
sum(nums) : gives the sum of all the elements in the list.
courses.index("History") : gives the index of the element (raises ValueError if it is not in the list).
'Art' in courses : checks if the element is present and returns a boolean value.
for item in courses:
    print(item) : iterates through the list and prints all the elements in it.
"""

# enumerate() gives the index and the value; start= sets the first index number.
for index, course in enumerate(courses, start=1):
    print(index, course)

# List to string and vice versa.
course_str = ", ".join(courses)  # join() needs every item to be a string.
print(course_str)

course_list = course_str.split(", ")
print(course_list)

help(map)