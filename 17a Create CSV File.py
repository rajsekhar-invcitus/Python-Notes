"""
17a - Create CSV File  (RUN THIS FIRST, before "17 CSV Module.py")

Creates names.csv (first_name, last_name, email) in the SAME folder
as this script, so file 17 always finds it.

Run order:
    1) 17a Create CSV File.py   <- this file (creates names.csv)
    2) 17 CSV Module.py
"""

import os

# Folder where THIS script lives (avoids FileNotFoundError from wrong paths)
folder = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(folder, "names.csv")

# A CSV is just plain text: one row per line, commas between fields.
# The first line is the header (field names).
rows = [
    "first_name,last_name,email",
    "John,Doe,john.doe@example.com",
    "Mary,Smith,mary.smith@example.com",
    "Raj,Kumar,raj.kumar@example.com",
    "Anita,Verma,anita.verma@example.com",
    "Sam,Wilson,sam.wilson@example.com",
]

with open(path, "w") as f:
    f.write("\n".join(rows) + "\n")

print("Created:", path)
