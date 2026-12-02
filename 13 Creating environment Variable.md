# Running Python Files and Setting PYTHONPATH

## 1. Running a Python file

### Windows CMD terminal
```
cd D:\Quant\python adv
python myfile.py
python "10 Functions.py"        (use quotes if the name has spaces)
python -i "10 Functions.py"     (run the file, then stay in the >>> prompt)
```
- Use `python` (or `py`). `python3` does not work on Windows.
- Tip: type the first letters of the filename and press Tab to autocomplete.

### Inside the Python interpreter (the >>> prompt)
```
python
>>> exec(open("10 Functions.py", encoding="utf-8").read())
>>> hello()
>>> exit()
```
- Start `python` from the same folder as the file, or give the full path.
- `import` does NOT work for names with spaces or a leading number.
  To import a file, name it like `functions.py`.

### Linux / Mac terminal
```
cd ~/projects/python_adv
python3 myfile.py
python3 "10 Functions.py"
python3 -i myfile.py
```
- Linux and Mac use the same commands. Use `python3` (on some systems `python` is missing or is old Python 2).
- Interpreter: type `python3`, then `exec(open("myfile.py").read())`. Exit with `exit()` or `Ctrl + D`.
- Check the version: `python3 --version`

### Common tools (all systems)
- Stop a running program: `Ctrl + C`
- Exit the interpreter: `exit()` (Windows also accepts `Ctrl + Z` then Enter)
- List files: `dir` (Windows) / `ls` (Linux, Mac)

---

## 2. How Python finds modules (sys.path)

Python searches these places, in order:
1. The folder of the script being run
2. Folders listed in the `PYTHONPATH` environment variable
3. The standard library and `site-packages`

`my_module` works right now because it sits in the same folder as the script.
If the script moves to another folder or drive, `import my_module` fails with
`ModuleNotFoundError` unless the module's folder is on the path.

Check the current search path:
```python
import sys
print(sys.path)
```

---

## 3. Adding a folder to the path

### Method 1: PYTHONPATH environment variable (permanent)

**Windows**
1. Press the Win key, search "Edit the system environment variables"
2. Click **Environment Variables**
3. Under **User variables**, click **New** (do NOT edit `Path`, that is only for programs like python.exe)
4. Variable name: `PYTHONPATH`
5. Variable value: `D:\Quant\python adv`
   - Several folders: separate with a semicolon `;`
6. Click OK on every window
7. Close and reopen VS Code and the terminal

**Linux / Mac**

Add this line to `~/.bashrc` (Linux) or `~/.zshrc` (Mac), then reopen the terminal:
```
export PYTHONPATH="/home/raj/modules"
```
- Several folders: separate with a colon `:`

### Method 2: sys.path.append (temporary, only for that script)
```python
import sys
sys.path.append("D:\\Quant\\python adv")
```

---

## 4. Test that it works

1. Copy your script to a different folder, e.g. `C:\test`
2. Run it before setting PYTHONPATH: you get `ModuleNotFoundError`
3. Set PYTHONPATH, reopen the terminal, run again: it works, and the module's
   folder appears in `sys.path`

Once the folder is on the path, any script on any drive can import the module.