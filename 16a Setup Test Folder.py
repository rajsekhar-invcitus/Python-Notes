"""
16a - Setup Test Folder  (RUN THIS FIRST, before "16 Automate Parsing and Renaming of Files.py")

Creates D:\\Quant\\test_folder with sample files named in the
Title-Course-#Number format, so file 16 has something safe to rename.

Run order:
    1) 16a Setup Test Folder.py      <- this file (creates the folder + sample files)
    2) 16 Automate Parsing and Renaming of Files.py
"""

import os

folder = r"D:\Quant\test_folder"

# Creates the folder if it is missing (no error if it already exists)
os.makedirs(folder, exist_ok=True)

# Sample files like: Earth-Our Solar System-#1.txt
# 10 and 11 are included on purpose to show why zfill() is needed
for n in [1, 2, 3, 10, 11]:
    path = os.path.join(folder, f"Earth-Our Solar System-#{n}.txt")
    open(path, "w").close()  # creates an empty file

print("Test folder ready:", folder)
print(os.listdir(folder))
