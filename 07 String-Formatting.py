''' Advanced operations for dicts, lists, numbers, dates'''


person = {'name': 'Raj', 'age': 20}
# using strings
concat = 'My name is ' + person['name'] + ' and I am ' + str(person['age']) + ' years old.'
# using format()
format = 'My name is {} and I am {} years old.'.format(person['name'], person['age'])
# using f strings
fstring = f"My name is {person['name']} and I am {person['age']} years old."
# unpack a dict straight into format()
unpack = 'My name is {name} and I am {age} years old.'.format(**person)
print(concat , format , fstring , unpack , sep = "\n")
# format specs inside f-strings
price = 1234.5
print (f"{price:,.2f}" )  # '1,234.50'



'''Format Function with PlaceHolders'''
tag = "Hi"
text = "This is a headline"
# fstring version : sentence =  "<{tag}>{text}</{tag}>"
# Format function fills the numbered placeholders with arguments in order.
sentence = "<{0}>{1}</{0}>".format(tag,text)
print(sentence)


class Person():
    def __init__(self , name , age ):
        self.name = name 
        self.age = age
p1 = Person("Raj" , 20)
classed_format = "My name is {0.name} and I am {0.age} years old.".format(p1)
classed_fstrng = f"My name is {p1.name} and I am {p1.age} years old."
print(classed_format, classed_fstrng, sep = "\n")


'''Number Formatting'''
pi = 3.14159265
print(f'{pi:.5f}')#after the decimal point 5 digits will be there

sentence3 = '1MB is equal to {} bytes'.format(1000**2)
print(sentence3)


'''DateTime'''
import datetime
my_date = datetime.datetime(2016, 9, 24, 12, 30, 45 )
print("\n\n\n", my_date)
# Format for date : March 31, 2016
# If there are anchangesin the symbols look for those in the python documentation on its official website.
sente = f'{my_date: %B %d, %Y}'
print(sente)

sentes = f'{my_date: %B %d, %Y} fell on a {my_date: %A } and was the {my_date: %j} day of the year.'
#keep in mind the spacing if using the format function.
#sentes = '{0: %B %d, %Y} fell on a {0: %A } and was the {0: %j} day of the year.'.format(my_date)
"""Here the format function will cause error as only one palceholder is provided to avoid it use placeholders index"""
print(sentes)