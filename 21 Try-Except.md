# 21. Using Try/Except Blocks for Error Handling

Notes from Corey Schafer's Python tutorial series.

`try`/`except` blocks let us replace confusing tracebacks with readable messages for everyday users.

## The four blocks

| Block | When it runs |
|---|---|
| `try` | Code that might raise an error |
| `except` | Only if a matching error is raised in `try` |
| `else` | Only if `try` finishes without an error |
| `finally` | Always, with or without an error |

```
No error:  try → else → finally
Error:     try → except → finally
```

## 1. The risky line must be inside `try`

This still crashes with `FileNotFoundError`, because `open()` is outside the block:

```python
f = open("testfile.txt")
try:
    pass
except Exception:
    pass
```

## 2. Catching an error

```python
try:
    f = open("testfile.txt")
except FileNotFoundError:
    print("Sorry, this file doesn't exist")
```

## 3. Be specific

`except Exception` catches almost every error, so one fixed message can be misleading. Put specific errors first and the general one last.

```python
try:
    f = open("test_file.txt")
    var = bad_var
except FileNotFoundError:
    print("Sorry, this file doesn't exist")
except Exception:
    print("Sorry, something went wrong")
```

If `test_file.txt` exists, this prints `Sorry, something went wrong`, because `bad_var` raises a `NameError`.

**Only the first error is raised.** The rest of the `try` block is skipped. If the file is missing, the `bad_var` line never runs.

## 4. Printing the actual error

```python
try:
    var = bad_var
except Exception as e:
    print(e)    # name 'bad_var' is not defined
```

## 5. `else` and `finally`

```python
try:
    f = open("test_file.txt")
except FileNotFoundError as e:
    print(e)
else:
    print(f.read())
    f.close()    # needed because we didn't use a context manager
finally:
    print("Executing Finally...")
```

`finally` is for cleanup, such as closing database connections. It runs even if an error isn't caught.

## 6. Raising errors yourself

Use `raise` when the code runs fine but something is still wrong for your purpose.

```python
try:
    f = open("corrupt_file.txt")
    if f.name == "corrupt_file.txt":
        raise Exception("File is corrupt")
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(e)
else:
    print(f.read())
finally:
    print("Executing Finally...")
```

Output when the file exists:

```
File is corrupt
Executing Finally...
```

Here `else` is skipped, so `f` is never closed explicitly. A context manager (`with open(...) as f:`) closes it automatically.
