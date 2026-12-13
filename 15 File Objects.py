import os
import tempfile

"""
15 - FILE OBJECTS: READING AND WRITING FILES (Python Beginner Playlist)

All demos run inside a throw-away sandbox folder (system temp directory),
so nothing real on your PC is touched. The sample files are created for you.
"""

# ---------------------------------------------------------------------
# 0. SANDBOX SETUP
# ---------------------------------------------------------------------
original_dir = os.getcwd()
sandbox = tempfile.mkdtemp(prefix="file_demo_")
os.chdir(sandbox)

# Sample text file to practise reading on (10 short lines)
with open("test.txt", "w") as f:
    for i in range(1, 11):
        f.write(f"This is test line number {i}\n")

# ---------------------------------------------------------------------
# 1. OPENING A FILE - open(filename, mode)
# ---------------------------------------------------------------------
# open() is a built-in function. It takes the file name and a MODE
# (both as strings) and returns a FILE OBJECT.
#
# Main modes:
#   'r'  read (default). Error if the file doesn't exist.
#   'w'  write. Creates the file if missing.
#        !! If the file already exists, its old content is ERASED !!
#   'a'  append. Adds to the end, keeps old content.
#   'x'  create new file only. Error if it already exists.
#
# Adding '+' allows BOTH reading and writing:
#   'r+'  read + write (file must exist, content is kept)
#   'w+'  write + read (content is erased first)
#   'a+'  append + read
# (There is no 'r+a' or 'w+a' - pick ONE of r / w / a, then add +.)
#
# Adding 'b' means BINARY mode (bytes instead of text): 'rb', 'wb'.

# The manual way (works, but risky - see section 2):
f = open("test.txt", "r")
print(f.name)      # test.txt  -> name of the file
print(f.mode)      # r         -> mode the file is open in
f.close()          # MUST close it yourself

# ---------------------------------------------------------------------
# 2. CONTEXT MANAGER - the better way (with ... as ...)
# ---------------------------------------------------------------------
# If you forget f.close(), the file stays open. Do that enough times and
# you use up the maximum number of file descriptors the system allows,
# and the program starts crashing (a "file leak").
#
# A context manager closes the file AUTOMATICALLY when the block ends,
# even if an error happens inside it. This is the recommended way.
with open("test.txt", "r") as f:
    print(f.name)
    print(f.mode)
    print(f.closed)    # False -> still open inside the block

print(f.closed)        # True  -> closed automatically outside the block

# Trying to read after the block ends raises an error:
try:
    f.read()
except ValueError as e:
    print("Error:", e)   # I/O operation on closed file.

# ---------------------------------------------------------------------
# 3. READING A FILE
# ---------------------------------------------------------------------
# a) read() - the WHOLE file as ONE string (newlines included)
with open("test.txt", "r") as f:
    f_contents = f.read()
    print(f_contents)

# b) readlines() - a LIST, one element per line.
#    Each element ends with '\n' because the newline character is
#    stored in the file itself (Python doesn't add it).
with open("test.txt", "r") as f:
    f_contents = f.readlines()
    print(f_contents)

# c) readline() - ONE line per call, moving forward each time.
#    (Careful: readline vs readlines differ by one 's'!)
#    print() adds its own newline, and the line already has one,
#    so use end='' to avoid blank lines in between.
with open("test.txt", "r") as f:
    f_contents = f.readline()
    print(f_contents, end="")
    f_contents = f.readline()
    print(f_contents, end="")

# d) Loop over the file object - best for large files.
#    It reads ONE line at a time, so the whole file is never loaded
#    into memory at once.
with open("test.txt", "r") as f:
    for line in f:
        print(line, end="")

# ---------------------------------------------------------------------
# 4. READING IN CHUNKS - read(size)
# ---------------------------------------------------------------------
# read(100) returns only the next 100 characters.
# Each call continues from where the last one stopped.
# When the file is finished, read() returns an EMPTY string ''.
# So: loop while the chunk has length > 0.
with open("test.txt", "r") as f:
    size_to_read = 10
    f_contents = f.read(size_to_read)

    while len(f_contents) > 0:
        print(f_contents, end="*")     # * shows where each chunk ends
        f_contents = f.read(size_to_read)
print()

# ---------------------------------------------------------------------
# 5. tell() AND seek() - position inside the file
# ---------------------------------------------------------------------
# f.tell()    -> current position (number of characters/bytes from start)
# f.seek(n)   -> move to position n. f.seek(0) = back to the start.
with open("test.txt", "r") as f:
    size_to_read = 10

    f_contents = f.read(size_to_read)
    print(f_contents)
    print(f.tell())          # 10

    f.seek(0)                # go back to the start
    f_contents = f.read(size_to_read)
    print(f_contents)        # same first 10 characters again
    print(f.tell())          # 10

# ---------------------------------------------------------------------
# 6. WRITING TO A FILE
# ---------------------------------------------------------------------
# 'w' mode creates test2.txt (or ERASES it if it already exists).
# Each write() continues where the last one stopped.
# write() adds NO spaces and NO newline - add '\n' yourself.
with open("test2.txt", "w") as f:
    f.write("Test")
    f.write("Test")

with open("test2.txt", "r") as f:
    print(f.read())          # TestTest  (no gap between them)

# seek() while writing: new text OVERWRITES what is at that position;
# it does not push the old text along (nothing is inserted).
with open("test2.txt", "w") as f:
    f.write("Test")
    f.seek(0)
    f.write("R")             # replaces only the first character

with open("test2.txt", "r") as f:
    print(f.read())          # Rest

# Appending ('a') keeps the old content and adds to the end:
with open("test2.txt", "a") as f:
    f.write("\nappended line")

with open("test2.txt", "r") as f:
    print(f.read())

# ---------------------------------------------------------------------
# 7. COPYING A TEXT FILE (nested context managers)
# ---------------------------------------------------------------------
# Open the source in 'r' and the copy in 'w', then write line by line.
with open("test.txt", "r") as rf:
    with open("test_copy.txt", "w") as wf:
        for line in rf:
            wf.write(line)

# ---------------------------------------------------------------------
# 8. COPYING AN IMAGE (or any non-text file) - BINARY MODE
# ---------------------------------------------------------------------
# Images are bytes, not text. Opening one in normal text mode ('r')
# makes Python try to decode the bytes as text and fail:
#   UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff ...
# Fix: use 'rb' (read binary) and 'wb' (write binary).

# Make a tiny fake "image" (a real JPEG also starts with the byte 0xff)
with open("bronx.jpg", "wb") as f:
    f.write(bytes([0xff, 0xd8, 0xff, 0xe0]) + bytes(range(256)) * 40)

# Text mode fails:
try:
    with open("bronx.jpg", "r", encoding="utf-8") as rf:
        for line in rf:
            pass
except UnicodeDecodeError as e:
    print("Error:", e)

# Binary mode works:
with open("bronx.jpg", "rb") as rf:
    with open("bronx_copy.jpg", "wb") as wf:
        for line in rf:
            wf.write(line)

# Better for big files: copy in CHUNKS, so you control how much sits in
# memory at once. When read() returns an empty bytes object, the file
# has ended, so the loop stops (without the last read() line inside the
# loop, it would run forever).
with open("bronx.jpg", "rb") as rf:
    with open("bronx_copy2.jpg", "wb") as wf:
        chunk_size = 4096
        rf_chunk = rf.read(chunk_size)

        while len(rf_chunk) > 0:
            wf.write(rf_chunk)
            rf_chunk = rf.read(chunk_size)

print(os.stat("bronx.jpg").st_size == os.stat("bronx_copy2.jpg").st_size)  # True

# ---------------------------------------------------------------------
# NOTES
# ---------------------------------------------------------------------
# - Text files: pass encoding="utf-8" to open() to avoid surprises,
#   because Windows' default text encoding is not always UTF-8.
# - OS module (file 14) = files/folders themselves (create, rename, delete).
#   File objects (this file) = the CONTENT inside a file.

# ---------------------------------------------------------------------
# CLEAN UP
# ---------------------------------------------------------------------
import shutil
os.chdir(original_dir)
shutil.rmtree(sandbox)
print("Sandbox removed.")
