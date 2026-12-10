import os
import tempfile
from datetime import datetime

"""
14 - OS MODULE (Python Beginner Playlist)

All demos below run inside a throw-away sandbox folder (created in the
system temp directory), so nothing real on your PC can be deleted or renamed.
"""

# ---------------------------------------------------------------------
# 0. SANDBOX SETUP (so every demo below is safe to run)
# ---------------------------------------------------------------------
original_dir = os.getcwd()
sandbox = tempfile.mkdtemp(prefix="os_demo_")

# ---------------------------------------------------------------------
# 1. dir(os)
# ---------------------------------------------------------------------
# dir() lists every function/attribute available inside a module.
# It works on any module, including third-party ones installed with pip.
print(dir(os))

# ---------------------------------------------------------------------
# 2. CURRENT WORKING DIRECTORY (cwd)
# ---------------------------------------------------------------------
# os.getcwd() returns the folder Python is currently working in.
print(os.getcwd())

# os.chdir(path) changes the working directory to the path you give.
os.chdir(sandbox)
print(os.getcwd())          # now it is the sandbox

# ---------------------------------------------------------------------
# 3. LISTING CONTENTS
# ---------------------------------------------------------------------
# os.listdir()      -> files AND folders in the cwd (default)
# os.listdir(path)  -> files AND folders inside that path instead
print(os.listdir())
print(os.listdir(sandbox))

# ---------------------------------------------------------------------
# 4. CREATING FOLDERS
# ---------------------------------------------------------------------
# os.mkdir("OS-Demo-1")   creates ONE folder.
#   Fails if the parent is missing (FileNotFoundError)
#   or the folder already exists (FileExistsError).
os.mkdir("OS-Demo-1")

# os.makedirs("OS-Demo-2/Sub-Dir-1") creates the whole chain:
#   top-level folder first, then the sub-folder inside it.
#   It is the recommended one - clean and handy.
#   Also fails if the final folder exists, unless exist_ok=True.
os.makedirs("OS-Demo-2/Sub-Dir-1")
os.makedirs("OS-Demo-2/Sub-Dir-1", exist_ok=True)   # no error now
print(os.listdir())

# ---------------------------------------------------------------------
# 5. REMOVING FILES AND FOLDERS (be careful!)
# ---------------------------------------------------------------------
# os.remove("file")    deletes ONE file. It is permanent - no recycle bin,
#                      no backup, no undo.
# os.rmdir("folder")   removes ONE EMPTY folder.
# os.removedirs("a/b/c")  removes c, then b, then a, as long as each
#                         one is empty.
#
# NOTE: neither rmdir nor removedirs deletes files inside a folder.
# If the folder is not empty, Python raises OSError.
# Pointing them at a file raises NotADirectoryError.
#
# Why prefer one-by-one (rmdir / remove)?
# removedirs wipes a whole chain at once (c, then b, then a), which is
# dangerous because there is no way to get anything back. Going one by
# one lets you check what you are deleting at each step.
os.rmdir("OS-Demo-1")
os.removedirs("OS-Demo-2/Sub-Dir-1")   # removes Sub-Dir-1, then OS-Demo-2
print(os.listdir())

# ---------------------------------------------------------------------
# 6. RENAMING
# ---------------------------------------------------------------------
# os.rename(old, new) - works for files and folders.
# It only changes the NAME (or moves it within the same drive);
# the file's content is untouched.
with open("demo.txt", "w") as f:
    f.write("hello os module")
os.rename("demo.txt", "demo_renamed.txt")
print(os.listdir())

# ---------------------------------------------------------------------
# 7. FILE INFORMATION - os.stat()
# ---------------------------------------------------------------------
# os.stat("file") returns many attributes of a file:
#   st_mode, st_ino, st_dev, st_nlink, st_uid, st_gid,
#   st_size  (size in bytes),
#   st_atime (last access), st_mtime (last modified), st_ctime (see below)
print(os.stat("demo_renamed.txt"))

# To get just ONE attribute, write its name after the call:
print(os.stat("demo_renamed.txt").st_size)

# The times are raw timestamps (seconds since 1 Jan 1970) - unreadable.
# Convert with datetime.fromtimestamp() to get a readable date and time.
mod_time = os.stat("demo_renamed.txt").st_mtime
print(datetime.fromtimestamp(mod_time))      # last modified, readable

# st_ctime: creation time on Windows, last metadata change on Linux/Mac.

# ---------------------------------------------------------------------
# 8. WALKING THROUGH A DIRECTORY TREE - os.walk()
# ---------------------------------------------------------------------
# Great for inspecting a whole project (e.g. a website folder) to see
# what exists and where. At each step it gives a 3-item tuple:
#   dirpath   -> the current folder path
#   dirnames  -> list of sub-folders in it
#   filenames -> list of files in it
os.makedirs("site/css")
with open("site/index.html", "w") as f:
    f.write("<h1>hi</h1>")
with open("site/css/style.css", "w") as f:
    f.write("h1 {}")

for dirpath, dirnames, filenames in os.walk("site"):
    print(f"Current Path: {dirpath}")
    print(f"Directories: {dirnames}")
    print(f"Files: {filenames}\n")
# Tip: with many folders the output gets long, so use clear,
# meaningful file/folder names.

# ---------------------------------------------------------------------
# 9. ENVIRONMENT VARIABLES
# ---------------------------------------------------------------------
# os.environ            -> all environment variables of this machine
# os.environ.get("X")   -> value of one variable (None if it doesn't exist)
# print(os.environ)

# The "HOME" variable exists on Linux/Mac. On WINDOWS the equivalent is
# "USERPROFILE", so os.environ.get("HOME") returns None there.
# This line works on both:
home = os.environ.get("HOME") or os.environ.get("USERPROFILE")
print(home)

# ---------------------------------------------------------------------
# 10. BUILDING PATHS - os.path.join()
# ---------------------------------------------------------------------
# Bad way: manual concatenation
#   file_path = home + "test.txt"
# This breaks because you must guess whether a "/" or "\\" is needed
# (and sometimes you end up with doubled slashes).
#
# Good way: os.path.join() adds the correct separator for your OS,
# so there is no guesswork.
file_path = os.path.join(home, "test.txt")
print(file_path)

# Creating the file at that path (write mode "w"):
# with open(file_path, "w") as f:
#     f.write("hello")      # <- creates test.txt in the home folder
# (commented out so the demo doesn't leave files in your home folder)

# ---------------------------------------------------------------------
# 11. os.path HELPERS
# ---------------------------------------------------------------------
# These work on the path STRING only - they do not check the disk.
# So "/tmp/test.txt" and a fake path both work fine here.
path = "/tmp/test.txt"
print(os.path.basename(path))   # 'test.txt'  -> last part (file or folder name)
print(os.path.dirname(path))    # '/tmp'      -> everything before the last slash
print(os.path.split(path))      # ('/tmp', 'test.txt') -> both as a tuple

# They split purely at the LAST separator. With "/tmp/folder" they will
# treat "folder" as the "name" - Python can't tell file from folder
# just by the text. Use isdir / isfile to find out what it really is.

# os.path.splitext() separates the extension from the rest.
print(os.path.splitext("/tmp/test.txt"))     # ('/tmp/test', '.txt')

# Checking whether things exist (these DO check the disk):
print(os.path.exists("/tmp/test.txt"))       # False for a fake path
print(os.path.isdir("/tmp/test.txt"))        # is it a real directory?
print(os.path.isfile("/tmp/test.txt"))       # is it a real file?
print(os.path.isfile("demo_renamed.txt"))    # True - we created it above

# ---------------------------------------------------------------------
# 12. os.path - IS IT A CLASS?
# ---------------------------------------------------------------------
# No. `os` is a MODULE and `os.path` is a SUBMODULE (it is really
# posixpath on Linux/Mac and ntpath on Windows, imported as os.path).
# That is how one `os.path` works the same on every operating system.
# A module can contain functions, classes, variables and other
# submodules; os.path is just a submodule of os.
print(os.path)

# ---------------------------------------------------------------------
# CLEAN UP - go back and delete the sandbox
# ---------------------------------------------------------------------
os.chdir(original_dir)
import shutil
shutil.rmtree(sandbox)     # deletes a folder AND everything inside it
print("Sandbox removed.")
