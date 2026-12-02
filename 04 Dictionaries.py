# They allow us to work in key : value pairs.
# Names used for this data type are hash maps , asssociative arrays in other programming languages.
empty_dict = {}
empty_dict1 = dict()


# Dictionaries are mutable, unordered collections of items.
# we look up for key and the defination of that key is the value.
# The key can only be of immutable data types like strings, numbers, or tuples.
# The value can be of any data type and can be duplicated.
student = {'name' : 'John', 'age' : 25, 'courses' : ['Math', 'CompSci']}
#print(student)
print(student['name'])  # Accessing the value of a key but gives key error if the key is not present
print(student.get('phone' , 'Not Found'))  # Accessing the value of a key using get() method
student['phone'] = '555-5555'  # Adding a new key-value pair to the dictionary



# updating values
student['age'] = 26  # Updating the value of an existing key
student.update({'name' : 'Jane', 'age' : 27, 'phone' : '555-5556'})  # Updating multiple key-value pairs
print(student)


# deleting / removing
age = student.pop('age')  # Removing a key-value pair using pop() method
del student['phone']  # Removing a key-value pair using del statement
print(student)
print(age)

"""
    student.clear()  # Removing all key-value pairs from the dictionary
    student.keys()  # Returns a view object that displays a list of all the keys in the dictionary
    student.values()  # Returns a view object that displays a list of all the values in
    student.items()  # Returns a view object that displays a list of all the key-value pairs in the dictionary
"""

for key , value in student.items():
    print(key, value)  # Looping through the dictionary and printing the key-value pairs