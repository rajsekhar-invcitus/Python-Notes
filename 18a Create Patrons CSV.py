"""
18a - Create Patrons CSV  (RUN THIS FIRST, before "18 Real World CSV Example.py")

Creates patrons.csv in the SAME folder as this script. The layout
matches what the tutorial code expects:

    row 1   header: FirstName, LastName, Email
    row 2   a row of "bad data" (to be skipped)
    rows    the real patrons (public contributors)
    "No Reward" row = divider. Everything AFTER it must be ignored.
"""

import os

folder = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(folder, "patrons.csv")

rows = [
    "FirstName,LastName,Email",                 # header
    "Test,Entry,ignore.this.row@example.com",   # bad data row (skipped)
    "John,Doe,john.doe@example.com",
    "Mary,Smith,mary.smith@example.com",
    "Raj,Kumar,raj.kumar@example.com",
    "Anita,Verma,anita.verma@example.com",
    "Sam,Wilson,sam.wilson@example.com",
    "No Reward,,",                              # divider: stop reading here
    "Hidden,Person,hidden.person@example.com",  # must NOT appear in the output
    "Also,Hidden,also.hidden@example.com",
]

with open(path, "w", newline="") as f:
    f.write("\n".join(rows) + "\n")

print("Created:", path)
