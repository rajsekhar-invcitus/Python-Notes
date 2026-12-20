# 23. Virtual Environments with `venv`

Notes from Corey Schafer's Python tutorial series.

A virtual environment keeps a project's packages inside that project's folder, so they don't mix with anything else on the system. Each project gets its own libraries and versions.

## 1. See what is installed globally

```
D:\Quant\python adv>pip list
Package       Version
------------- --------
numpy         2.4.6
opencv-python 5.0.0.93
pillow        12.3.0
pip           22.3
setuptools    65.5.0
```

`pip list` shows every library installed with the `pip` installer.

## 2. Create the environment

```
python -m venv <venv_name>
```

Example:

```
D:\Quant\python adv>python -m venv project_environ
```

A new folder called `project_environ` appears in the project directory. Running `pip list` again still shows the global packages, because the environment isn't active yet.

## 3. Activate it

On Windows (Command Prompt):

```
project_environ\Scripts\activate.bat
```

The prompt now starts with the environment name:

```
(project_environ) D:\Quant\python adv>pip list
Package    Version
---------- -------
pip        22.3
setuptools 65.5.0
```

Inside the environment only `pip` and `setuptools` are installed. numpy, opencv and pillow are not visible, so it is a clean slate. Anything installed now goes into this folder only.

To leave the environment:

```
deactivate
```

## 4. requirements.txt

`pip freeze` lists every package in the active environment with its exact version. The `>` saves the output into a file instead of printing it:

```
(project_environ) D:\Quant\python adv>pip install requests
(project_environ) D:\Quant\python adv>pip freeze > requirements.txt
```

Anyone can then recreate the same environment:

```
pip install -r requirements.txt
```

`-r` means read the package list from the file.

## 5. Keep it out of GitHub

Don't upload the environment folder. It is large and specific to one machine. Add it to `.gitignore`:

```
project_environ/
```

Upload `requirements.txt` instead.

## 6. Deleting files on Windows

`rm` is a Linux/Mac command and fails in Command Prompt. The Windows equivalent is `del`:

```
dir *.csv      :: preview first
del *.csv
```

## Quick reference

| Command | What it does |
|---|---|
| `pip list` | Show installed packages |
| `python -m venv <name>` | Create an environment |
| `<name>\Scripts\activate.bat` | Activate it (Windows cmd) |
| `deactivate` | Leave the environment |
| `pip freeze > requirements.txt` | Save installed packages and versions |
| `pip install -r requirements.txt` | Install everything from the file |
| `del *.csv` | Delete files in Windows cmd |
