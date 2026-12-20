# 25 - Python Comprehensions: How They Work and Why You Should Use Them
# Corey Schafer's Python series (advanced section)
#
# A comprehension builds a list, dictionary or set from a loop in ONE line.
# Order: the value to store, then the for loop, then an optional if.
#     [value  for item in iterable  if condition]


# 1. Normal loop vs list comprehension
squares = []
for n in range(5):
    squares.append(n * n)
print("1. loop:         ", squares)           # [0, 1, 4, 9, 16]

squares = [n * n for n in range(5)]
print("1. comprehension:", squares)           # [0, 1, 4, 9, 16]
# Read it as: "give me n * n for each n in range(5)"


# 2. With a condition at the end
evens = [n for n in range(10) if n % 2 == 0]
print("2.", evens)                            # [0, 2, 4, 6, 8]


# ---------------------------------------------------------------
# Part 1 (my notes): list comprehensions vs loops, map and filter
# ---------------------------------------------------------------
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# 3. Squares of every number
# my_list = []
# for n in nums:
#     my_list.append(n**2)
# print(my_list)
print("3.", [n * n for n in nums])


# 4. The same thing with map + lambda
print("4.", list(map(lambda n: n * n, nums)))
# map + lambda does the same job, but you need some experience to read it.
# A comprehension is easier to read.


# 5. Only the even numbers: comprehension vs filter + lambda
my_list = [n for n in nums if n % 2 == 0]
print("5. comprehension:", my_list)

# The same thing written with filter + lambda:
my_list = list(filter(lambda n: n % 2 == 0, nums))
print("5. filter:       ", my_list)


# 6. Two loops in one comprehension
# I want a (letter, num) pair for each letter in 'abcd' and each number in '0123'
# test = []
# for letter in 'abcd':
#     for num in range(4):
#         test.append((letter, num))
# print(test)
print("6.", [(letter, num) for letter in 'abcd' for num in range(4)])
# - The names inside the tuple must match the loop variables (letter, num)
# - The for loops are written in the same order as the nested loops,
#   outer loop first (letter), inner loop second (num)


# ---------------------------------------------------------------
# Part 2 (my notes): dictionary comprehensions
# ---------------------------------------------------------------
names = ['Bruce', 'Clark', 'Peter', 'Logan', 'Wade', 'Tony']
heroes = ['BatMan', 'SuperMan', 'SpiderMan', 'Wolverine', 'Deadpool', 'IronMan']

# zip() pairs the two lists up. In Python 3 it is an iterator,
# so printing it only shows the object, not the pairs.
print("7.", zip(names, heroes))     # <zip object at 0x...>


# 8. I want a dict {'name': 'hero'} for each name, hero in zip(names, heroes)
my_dict = {}
for name, hero in zip(names, heroes):
    my_dict[name] = hero
print("8. loop:         ", my_dict)

# The same thing as a dictionary comprehension:
# {key: value for key, value in iterable}
print("8. comprehension:", {name: hero for name, hero in zip(names, heroes)})


# 9. With a condition to exclude Tony from the dictionary
print("9.", {name: hero for name, hero in zip(names, heroes) if name != 'Tony'})


# ---------------------------------------------------------------
# Part 3 (my notes): set comprehensions
# ---------------------------------------------------------------
# A set only keeps unique values, so duplicates are removed automatically.
nums = [1, 1, 2, 1, 3, 4, 3, 4, 5, 5, 6, 7, 8, 7, 9, 9]

# 10. Loop version
my_set = set()
for n in nums:
    my_set.add(n)
print("10. loop:         ", my_set)

# The same thing as a set comprehension: {value for item in iterable}
print("10. comprehension:", {num for num in nums})    # {1, 2, 3, 4, 5, 6, 7, 8, 9}

# Dictionary and set comprehensions both use { }.
# Dictionary: {key: value for ...}   Set: {value for ...}


# ---------------------------------------------------------------
# Part 4 (my notes): generator expressions
# ---------------------------------------------------------------
# I want to yield n*n for each 'n' in nums
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# With a generator function we have to define a function and then use it:
# def gen_func(nums):
#     for n in nums:
#         yield n * n
#
# my_gen = gen_func(nums)     # calling the function CREATES the generator
# for i in my_gen:            # loop over the generator (no brackets after my_gen)
#     print(i)

# With a generator expression we don't need to do anything like that.
# It is a comprehension written with ( ) instead of [ ]:
my_gen = (n * n for n in nums)
for i in my_gen:
    print("11.", i)

# Notes on generators
# - They produce one value at a time instead of building the whole list in
#   memory, so they are much better for very large data.
# - They can only be read through once. After the loop above, my_gen is empty:
print("11. second pass:", list(my_gen))     # []
# - Use next(my_gen) to pull one value at a time.


# Summary of the 4 comprehension types
#   list:       [n * n for n in nums]
#   dictionary: {k: v for k, v in zip(a, b)}
#   set:        {n for n in nums}
#   generator:  (n * n for n in nums)
