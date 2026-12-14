"""
>>> RUN FIRST: "17a Create CSV File.py"  (creates names.csv in this folder)
>>> THEN run this file.

17 - CSV Module: how to read, parse and write CSV files
(Corey Schafer, Python Beginner Tutorials)

WHAT IS A CSV FILE?
    CSV = Comma-Separated Values. A plain-text table:
    each line is a ROW, commas separate the FIELDS (columns).

        first_name,last_name,email
        John,Doe,john.doe@example.com

    Here there are 3 fields: first name, last name, email.
    Other delimiters (tab, |, ;) are possible, but the comma is the
    default and the format is named after it.

WHY IT MATTERS FOR QUANT
    Historical trade / price data (date, open, high, low, close, volume)
    comes as CSV. Reading it in Python is the first step of backtesting.

THE csv MODULE
    Splits the lines into fields for us, so we don't have to do
    line.split(',') by hand (and it handles tricky cases like commas
    inside quotes).
    A "dialect" defines the format rules. The default dialect ('excel')
    uses a comma as the delimiter, so no change is needed for normal files.
"""

import csv
import os

# Open names.csv from the same folder as this script
folder = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(folder, "names.csv")

# ---------------------------------------------------------------
# 1) READING A CSV FILE
# ---------------------------------------------------------------
# Same pattern as file objects (note 15): open() inside a context
# manager, so the file closes automatically.
with open(path, "r") as csv_file:
    # csv.reader(file) -> reader object (default delimiter is ',')
    csv_reader = csv.reader(csv_file)

    # print(csv_reader)
    # Printing the reader directly only shows the object and its
    # memory location, e.g. <_csv.reader object at 0x000001...>
    # The data is only produced when we LOOP over it.

    # Finite loop over the rows, so a for loop (not while):
    for line in csv_reader:
        print(line)
        # Each row comes out as a LIST of strings:
        # ['John', 'Doe', 'john.doe@example.com']
        # The first row is the header: ['first_name', 'last_name', 'email']

# ---------------------------------------------------------------
# 2) ACCESSING ONE FIELD (rows are LISTS, so use list indexing/slicing)
# ---------------------------------------------------------------
print("\n--- 2) one field / slice ---")
with open(path, "r") as csv_file:
    csv_reader = csv.reader(csv_file)
    for line in csv_reader:
        print(line[2])      # only the email (index 2)
        # print(line[0:2])  # slice: first_name and last_name, skips email

# ---------------------------------------------------------------
# 3) SKIPPING THE HEADER ROW with next()
# ---------------------------------------------------------------
# Problem: the first row is 'email' (the header), not an email.
# next(csv_reader) consumes the first row, so the loop starts
# from the second row. Put it AFTER creating the reader and
# BEFORE the for loop.
print("\n--- 3) skip header ---")
with open(path, "r") as csv_file:
    csv_reader = csv.reader(csv_file)
    next(csv_reader)
    for line in csv_reader:
        print(line[2])

# ---------------------------------------------------------------
# 4) WRITING A CSV FILE with csv.writer (custom delimiter)
# ---------------------------------------------------------------
# Open a second file in 'w' mode inside the reading block, so we can
# read a row and write it straight out.
# newline='' is needed on Windows when writing CSV, otherwise you get
# a blank line between every row.
out_hyphen = os.path.join(folder, "new_names.csv")

with open(path, "r") as csv_file:
    csv_reader = csv.reader(csv_file)

    with open(out_hyphen, "w", newline="") as new_file:
        csv_writer = csv.writer(new_file, delimiter="-")  # hyphen as delimiter

        # the for loop goes INSIDE the writing block;
        # print(line) is replaced by writerow(line)
        for line in csv_reader:
            csv_writer.writerow(line)

# No output in the terminal (we only wrote to a file). Check it by
# opening new_names.csv in the folder, or print it:
with open(out_hyphen, "r") as f:
    print("\n--- 4) new_names.csv (hyphen delimited) ---")
    print(f.read())

# Why writerow() is handy: if a value already contains the delimiter
# (e.g. an email like john-doe@x.com when delimiter is '-'), the csv
# module wraps that value in quotes so it is NOT split wrongly.

# ---------------------------------------------------------------
# 5) TAB DELIMITER and the WRONG-DELIMITER problem
# ---------------------------------------------------------------
# The second most common delimiter is the TAB, escape sequence '\t'.
out_tab = os.path.join(folder, "new_names_tab.csv")

with open(path, "r") as csv_file:
    csv_reader = csv.reader(csv_file)
    with open(out_tab, "w", newline="") as new_file:
        csv_writer = csv.writer(new_file, delimiter="\t")
        for line in csv_reader:
            csv_writer.writerow(line)

# To READ a file back, the reader must be told the SAME delimiter.
print("--- 5) reading the tab file ---")
with open(out_tab, "r") as f:
    print("wrong (default comma):")
    for line in csv.reader(f):
        print(line)   # each row = ONE long string: ['John\tDoe\tjohn.doe@...']
        break         # one row is enough to see the problem

with open(out_tab, "r") as f:
    print("right (delimiter='\\t'):")
    for line in csv.reader(f, delimiter="\t"):
        print(line)   # 3 separate fields again
        break

# ---------------------------------------------------------------
# 6) DictReader: rows as DICTIONARIES (the better way)
# ---------------------------------------------------------------
# csv.DictReader uses the header row as KEYS, so:
#   - no need for next() to skip the header
#   - access by field NAME instead of index number
# Field names = keys, the data = values:
#   {'first_name': 'John', 'last_name': 'Doe', 'email': 'john.doe@...'}
# (Python 3.8+ gives normal dicts; older versions gave OrderedDict.)
print("\n--- 6) DictReader ---")
with open(path, "r") as csv_file:
    csv_reader = csv.DictReader(csv_file)
    for line in csv_reader:
        print(line)           # whole dict
        print(line["email"])  # one field by name

# ---------------------------------------------------------------
# 7) DictWriter: writing dictionaries to a CSV file
# ---------------------------------------------------------------
# Unlike DictReader, DictWriter NEEDS the field names, because it has
# to know which keys to write and in what order.
# 3 arguments: the file, fieldnames=..., delimiter=...
out_dict = os.path.join(folder, "new_names_dict.csv")

with open(path, "r") as csv_file:
    csv_reader = csv.DictReader(csv_file)

    with open(out_dict, "w", newline="") as new_file:
        fieldnames = ["first_name", "last_name", "email"]
        csv_writer = csv.DictWriter(new_file, fieldnames=fieldnames, delimiter="\t")

        csv_writer.writeheader()   # writes the field names as the first row

        for line in csv_reader:
            csv_writer.writerow(line)

# ---------------------------------------------------------------
# 8) REMOVING A COLUMN (e.g. email)
# ---------------------------------------------------------------
# Two changes needed:
#   1) del line["email"] inside the loop (removes it from each row)
#   2) remove "email" from the fieldnames list too
# If you forget #2 the column is still written (as empty values).
# If you do #2 but forget #1, DictWriter raises ValueError.
out_noemail = os.path.join(folder, "new_names_noemail.csv")

with open(path, "r") as csv_file:
    csv_reader = csv.DictReader(csv_file)

    with open(out_noemail, "w", newline="") as new_file:
        fieldnames = ["first_name", "last_name"]   # email removed here
        csv_writer = csv.DictWriter(new_file, fieldnames=fieldnames, delimiter="\t")
        csv_writer.writeheader()

        for line in csv_reader:
            del line["email"]                      # and removed here
            csv_writer.writerow(line)

with open(out_noemail, "r") as f:
    print("\n--- 8) email column removed ---")
    print(f.read())

# ---------------------------------------------------------------
# QUICK RECAP
# ---------------------------------------------------------------
# csv.reader(f, delimiter=',')         -> rows as LISTS
# next(reader)                         -> skip the header row
# csv.writer(f, delimiter='-')         -> .writerow(list)
# csv.DictReader(f)                    -> rows as DICTS (header = keys)
# csv.DictWriter(f, fieldnames=[...])  -> .writeheader(), .writerow(dict)
# The reader must use the SAME delimiter the file was written with.
# open(..., 'w', newline='') when writing CSV on Windows.
# Quant use: load historical OHLCV price CSVs, then backtest.
