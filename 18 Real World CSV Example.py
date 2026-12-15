"""
>>> RUN FIRST: "18a Create Patrons CSV.py"  (creates patrons.csv in this folder)
>>> THEN run this file.

18 - Real World Example: Parsing Names From a CSV to an HTML List
(Corey Schafer, Python Beginner Tutorials)

WHAT IS PARSING?
    Reading raw data (text) and breaking it into a structured form the
    program can use. Here: read each CSV line, pull out the first and
    last name, and then turn those names into an HTML list.

THE TASK
    patrons.csv has a header, one row of bad data, the real names, and
    then a "No Reward" row. Everything after "No Reward" is NOT wanted.
    Goal: output a paragraph with the count + an HTML <ul> list of names.

    <p>There are currently 5 public contributors. Thank you!</p>
    <ul>
        <li>John Doe</li>
        ...
    </ul>
"""

import csv
import os

folder = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(folder, "patrons.csv")

# ---------------------------------------------------------------
# VERSION 1: csv.reader (rows are LISTS, so use index numbers)
# ---------------------------------------------------------------
print("=== VERSION 1: csv.reader ===")

html_output = ""
names = []

with open(path, "r") as data_file:
    csv_data = csv.reader(data_file)

    # We don't want the header or the first row of bad data,
    # so skip TWO rows with next()
    next(csv_data)  # skip the header row
    next(csv_data)  # skip the bad-data row

    for row in csv_data:
        if row[0] == "No Reward":
            break  # divider reached: stop the loop completely
        names.append(f"{row[0]} {row[1]}")  # first name + last name

# Build the HTML as one string.
# \n = new line, \t = tab (indentation), so the output is readable.
html_output += f"<p>There are currently {len(names)} public contributors. Thank you!</p>"
html_output += "\n<ul>"

for name in names:
    html_output += f"\n\t<li>{name}</li>"

html_output += "\n</ul>"

print(html_output)

# ---------------------------------------------------------------
# VERSION 2: csv.DictReader (rows are DICTS, use field NAMES)
# ---------------------------------------------------------------
# Differences from version 1:
#   - DictReader uses the header row as keys automatically, so the
#     header is already consumed -> only ONE next() is needed
#     (it skips the bad-data row).
#   - row["FirstName"] instead of row[0]: easier to read.
#
# !! Keys are CASE-SENSITIVE and must match the header exactly.
#    Writing row["Firstname"] when the header says FirstName gives
#    KeyError. (My first attempt had this typo: Firstname / Lastname.)
#
# !! Using double quotes inside an f-string that also uses double
#    quotes, f"{row["FirstName"]}", only works in Python 3.12+.
#    On older versions it is a SyntaxError. Safe way: use single
#    quotes inside, f"{row['FirstName']}".
print("\n=== VERSION 2 (fixed): csv.DictReader ===")

html_output = ""
names = []

with open(path, "r") as data_file:
    csv_data = csv.DictReader(data_file)

    # Header already used as keys. Skip just the first row of bad data.
    next(csv_data)

    for row in csv_data:
        if row["FirstName"] == "No Reward":
            break
        names.append(f"{row['FirstName']} {row['LastName']}")

html_output += f"<p>There are currently {len(names)} public contributors. Thank you!</p>"
html_output += "\n<ul>"

for name in names:
    html_output += f"\n\t<li>{name}</li>"

html_output += "\n</ul>"

print(html_output)

# ---------------------------------------------------------------
# QUICK RECAP
# ---------------------------------------------------------------
# reader:      next() x2 (header + bad row), row[0], row[1]
# DictReader:  next() x1 (bad row only),     row['FirstName'], row['LastName']
# break        -> leaves the loop at the "No Reward" divider
# len(names)   -> how many names were collected (the count in the <p>)
# \n and \t    -> new line and indentation inside the HTML string
# Same pattern for quant: skip junk rows, stop at a marker row, then
# pull out only the columns you need.
