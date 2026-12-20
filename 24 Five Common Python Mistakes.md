# 24. Five Common Python Mistakes (and How to Fix Them)

Notes from the last video of Corey Schafer's Python beginner playlist.

1. Mixing tabs and spaces
2. Naming conflicts
3. Mutable default arguments
4. Exhausting iterators
5. Importing with `*`

---

## 1. Tabs and spaces

Python decides which lines belong to a block (`for`, `if`, `def`) by their indentation. If one line is indented with a tab and the next with spaces, they can look identical on screen but Python treats them as different. In a file of 500+ lines this is nearly impossible to spot by eye, and the program stops with:

```
TabError: inconsistent use of tabs and spaces in indentation
IndentationError: unexpected indent
```

**Fix:**

- Use a proper code editor (VS Code, PyCharm, Sublime Text, Eclipse and so on) and set the Tab key to insert spaces. PEP 8 recommends 4 spaces per level.
- Use a linter such as **Pylint**, which flags these problems across the whole file.
- If a file is already mixed, most editors have a "convert indentation to spaces" command.

---

## 2. Naming conflicts

### a) Naming your file after a module

If your file is called `math.py`, then this imports from your file instead of the standard library:

```python
from math import radians, sin
```

```
ImportError: cannot import name 'radians' from 'math'
```

**Fix:** rename your file to something that isn't a standard library module (`math_practice.py`). Also delete the `__pycache__` folder if the error stays.

### b) Naming a variable after a function

```python
from math import radians, sin

radians = radians(90)     # radians is now a float, not a function
rad_45 = radians(45)      # TypeError: 'float' object is not callable
print(rad_45)
```

**Fix:** use different names for your variables:

```python
rad = radians(90)
rad_45 = radians(45)
print(rad_45)
```

Rule: never name a variable, function or file after something that already exists, whether it's a built-in, a standard library name or an installed library. This applies to every language, not just Python.

---

## 3. Mutable default arguments

```python
def add_employee(emp, emp_list=[]):
    emp_list.append(emp)
    print(emp_list)

add_employee("Corey")   # ['Corey']
add_employee("John")    # ['Corey', 'John']
add_employee("Jane")    # ['Corey', 'John', 'Jane']
```

Default values are created **once**, when Python first reads the `def` line, not each time the function is called. So the same list is reused and keeps growing. The code inside the function body runs on every call, but the defaults do not get rebuilt.

Passing your own list each time avoids it for that call, but it is not the real fix.

**Fix:** use `None` as the default and create the list inside the function:

```python
def add_employee(emp, emp_list=None):
    if emp_list is None:
        emp_list = []
    emp_list.append(emp)
    print(emp_list)

add_employee("Corey")   # ['Corey']
add_employee("John")    # ['John']
add_employee("Jane")    # ['Jane']
```

### Second example: default time

```python
from datetime import datetime
import time

def display_time(time_to_print=datetime.now()):    # evaluated once!
    print(time_to_print.strftime("%B %d, %Y %H:%M:%S"))

display_time()
time.sleep(1)
display_time()      # prints the same time again
```

**Fix:**

```python
def display_time(time_to_print=None):
    if time_to_print is None:
        time_to_print = datetime.now()
    print(time_to_print.strftime("%B %d, %Y %H:%M:%S"))

display_time()
time.sleep(1)
display_time()      # now 1 second later
time.sleep(1)
display_time()      # 2 seconds later
```

Rule: if a default value should be fresh on every call (a list, dictionary, current time), set it to `None` and create it inside the function.

---

## 4. Exhausting iterators (Python 2 vs 3)

In Python 3, `zip()` returns an **iterator**, not a list. An iterator can only be read through once.

```python
names = ["Peter Parker", "Clark Kent", "Wade Wilson", "Bruce Wayne"]
heroes = ["Spider-Man", "Superman", "Deadpool", "Batman"]

identities = zip(names, heroes)

print(identities)       # <zip object at 0x...>, not the data

print(list(identities)) # [('Peter Parker', 'Spider-Man'), ...] but this uses it up

for identity in identities:
    print("{} is actually {}".format(identity[0], identity[1]))
# prints nothing, the iterator is already exhausted
```

In Python 2, `zip()` returned a list, so old code like this worked. In Python 3 the `for` loop alone works, but `print(list(identities))` first empties the iterator.

**Fix:** convert to a list once when you create it:

```python
identities = list(zip(names, heroes))

print(identities)       # list of 2-element tuples
for identity in identities:
    print("{} is actually {}".format(identity[0], identity[1]))
```

A list can be printed and looped over as many times as you like. Generators and iterators get their own tutorial later.

---

## 5. Importing with `*`

```python
import os
os.rename("a.txt", "b.txt")     # module name first, then function

from os import rename
rename("a.txt", "b.txt")        # shorter, but only rename is imported
remove("b.txt")                 # NameError: remove was not imported
```

The wildcard imports everything:

```python
from os import *
```

Problems:

- Your namespace fills with names you don't need, and it's unclear where a name came from.
- If your own function has the same name as one from `os`, one silently overwrites the other.
- If you star-import from several modules that share a name (like `escape`), the last one wins, and it is hard to debug.

**Fix:** import only what you need, with an alias if names clash:

```python
from html import escape as h_escape
from glob import escape as g_escape
```

Or import the whole module and use its name:

```python
import html
import glob

print(html.escape("<b>hi</b>"))
print(glob.escape("file[1].txt"))
```

---

## Summary

| Mistake | Fix |
|---|---|
| Mixed tabs and spaces | Good editor, Tab inserts spaces, use Pylint |
| Naming conflicts | Don't reuse existing names for files or variables |
| Mutable default arguments | Default to `None`, create the object inside the function |
| Exhausted iterators | `list(zip(...))` when you need to reuse the data |
| `from x import *` | Import only what you need, or `import x` |

This ends the Python beginner playlist. The video was sponsored by Skillshare.
