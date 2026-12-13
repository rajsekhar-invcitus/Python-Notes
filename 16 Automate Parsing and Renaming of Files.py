"""
>>> RUN FIRST: "16a Setup Test Folder.py"  (creates D:\\Quant\\test_folder with sample files)
>>> THEN run this file. Without the setup file you get FileNotFoundError on os.chdir.

16 - Automate Parsing and Renaming of Multiple Files
(Corey Schafer, Python Beginner Tutorials)

IDEA
    You cloned a repo / downloaded a course with hundreds of files.
    Instead of renaming them by hand, a small script can parse each
    file name and rename all of them into the format you want.

    Example file names in the folder:
        Earth-Our Solar System-#1.mp4
        Earth-The Moon-#10.mp4
        Earth-Mars-#2.mp4
    Three parts separated by hyphens: title - course - number
    Target format:  01-Earth-Our Solar System.mp4  (sorts correctly)

!! os.rename() changes files for real and cannot be undone.
   Always test with print() first, and run on a COPY of the folder.
"""

import os

# ---------------------------------------------------------------
# STEP 1: Move into the target folder
# ---------------------------------------------------------------
# os.chdir(path) = change directory. Path is passed as an argument.
# Use a raw string r"..." on Windows so backslashes are not escapes.
os.chdir(r"D:\Quant\test_folder")  # <-- change to your folder

# Confirm we are really in the right place
print(os.getcwd())  # get current working directory

# ---------------------------------------------------------------
# STEP 2: Loop over every file in the folder
# ---------------------------------------------------------------
# for loop (not while): we are going through a known list of items,
# so no condition is needed.
# os.listdir() with no argument lists the current directory.
for f in os.listdir():
    # os.path.splitext() splits name and extension into a TUPLE:
    #   'Earth-Our Solar System-#1.mp4' -> ('Earth-Our Solar System-#1', '.mp4')
    # print(os.path.splitext(f))   # first version: just see the tuples

    # Better: unpack the tuple into two variables.
    # Variables are overwritten on every loop pass automatically.
    file_name, file_ext = os.path.splitext(f)
    print(file_name)

    # -----------------------------------------------------------
    # STEP 3: Split the name into its parts
    # -----------------------------------------------------------
    # split('-') breaks the string at every hyphen (hyphens are removed).
    # 3 parts -> must unpack into exactly 3 variables.
    f_title, f_course, f_num = file_name.split("-")

    # -----------------------------------------------------------
    # STEP 4: Clean each part
    # -----------------------------------------------------------
    # strip() removes unwanted spaces from both ends
    f_title = f_title.strip()
    f_course = f_course.strip()

    # '#1' -> strip spaces, then slice [1:] to drop the '#' at index 0
    f_num = f_num.strip()[1:]

    # -----------------------------------------------------------
    # STEP 5: Fix the sorting problem with zfill()
    # -----------------------------------------------------------
    # Sorting file names is TEXT sorting, character by character:
    #     1, 10, 2, 3   <- wrong order ('1' then '10' then '2')
    # Fix: give every number the same width using leading zeros:
    #     01, 02, 03, 10
    # str.zfill(width) pads the string with zeros on the left until
    # it is `width` characters long.
    #     '1'.zfill(2)  -> '01'
    #     '1'.zfill(3)  -> '001'
    f_num = f_num.zfill(2)

    # -----------------------------------------------------------
    # STEP 6: Build the new name with an f-string
    # -----------------------------------------------------------
    new_name = f"{f_num}-{f_title}-{f_course}{file_ext}"
    print(new_name)  # TEST FIRST: only print, don't rename yet

    # -----------------------------------------------------------
    # STEP 7: Rename (uncomment only after the prints look right)
    # -----------------------------------------------------------
    # os.rename(old_name, new_name)
    # os.rename(f, new_name)

# ---------------------------------------------------------------
# CHECK THE RESULT
# ---------------------------------------------------------------
# Open the folder, or use a terminal (cmd / PowerShell / Linux):
#     dir        (Windows)
#     ls         (Linux / Mac)
# or run this file again and read the printed names.

# ---------------------------------------------------------------
# QUICK RECAP
# ---------------------------------------------------------------
# os.chdir(path)          -> go to a folder
# os.getcwd()             -> where am I now?
# os.listdir()            -> all files/folders in the current folder
# os.path.splitext(f)     -> (name, extension) tuple
# str.split('-')          -> break a string into parts
# str.strip()             -> remove spaces at both ends
# str[1:]                 -> slice: everything after index 0
# str.zfill(n)            -> pad with leading zeros to n characters
# os.rename(old, new)     -> rename a file (permanent!)
