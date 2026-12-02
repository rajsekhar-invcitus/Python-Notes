import os
# Shows us all the functions available in OS module.
print(dir(os))
# Wht is the current working directory
print(os.getcwd())
# To change the directory
os.chdir('practice_folder_path')
print(os.getcwd())
# Lists the content of a Folder
print(os.listdir('practice_folder_path'))


"""creating a folder/file"""
# os.mkdir("OS-Demo-2") creates one folder. 
# It fails if the parent folder is missing, 
# or if the folder already exists (FileExistsError)


# os.makedirs("OS-Demo-2/Sub-Dir-1") creates the 
# whole chain, including any missing parents. It also 
# fails if the final folder already exists, unless you 
# add exist_ok=True.

"""To Remove a Folder"""
# Function	                What it does
# os.rmdir("folder")	    Removes one empty folder
# os.removedirs("a/b/c")	Removes c, then b, then a, as 
#                           long as each one is empty
# If you point them at a file, Python raises an error 
# (NotADirectoryError)
# rmdir is better for deleting one by one as removed dirs removes all 
# at once like  \a\b\c first c then b then a which is dangerous so better to 
# to go one by one


"""To rename a file or folder"""
# os.rename(old, new)

"""To get information about our files"""
# print(os.stat('any_file'))
# this gives many attributes of file like the size, uid and many more.
# print(os.stat('practice_file').st_size) gives the value of the size attribute of the file
# st_mtime gives the last modification time in some gibbrish time stamp
# to get the time in date time format we use datetime module
# from datetime import datetime 
# mod_time = os.stat("practice_folder").st_mtime
# print(datetime.fromtimestamp(mod_time))


"""
Traversing a route path
for dirpath, dirnames, filenames in os.walk('route_path'):
    print(f"Current Path: {dirpath}\nDirectories: {dirnames}\nFiles: {filenames}\n\n")
"""

# Getting Environment Variables
# print(os.environ) : prints all the environment variables
# print(os.environ.get("")) : prints the location of the specified environment varible only
# adding a file/folder to the environment variable path
# some concatenate it like 
# file_path = os.environ.get(){# :of some attribute } + "test.txt"
# print(file_path)
# doing it this way causes problems in remembering the positions of each \.

# Better way of doing this is using
# print(os.path.join(os.environ.get("HOME"), "test.txt")) 