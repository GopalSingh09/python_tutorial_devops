# Module 3: Files and the Operating System

## Learning goal

In this module, you will learn how Python works with files and folders. DevOps scripts often read application logs, check files, create folders, save reports and read settings.

By the end, you should be able to read a log file, find lines containing `ERROR`, save those lines in a report, check whether a path exists and read an environment variable.

---

# Part 1: Understanding File Paths

## 1. What is a file path?

A **file path** tells the computer where a file or folder is stored.

For example:

```text
Documents/notes.txt
```

This means that `notes.txt` is inside the `Documents` folder.

A path can point to a file, a folder, or a file inside a folder.

## 2. Absolute paths and relative paths

An **absolute path** gives the full location of a file or folder.

Windows example:

```text
C:\Users\Alex\Documents\notes.txt
```

Linux example:

```text
/home/alex/Documents/notes.txt
```

A **relative path** describes a location starting from the current working directory.

For example:

```text
logs/application.log
```

Python starts from the current working directory, enters the `logs` folder and looks for `application.log`.

The same relative path can point to different locations if the current working directory changes.

## 3. Current working directory

The **current working directory** is the folder Python uses as the starting point for relative paths.

```python
from pathlib import Path

current_folder = Path.cwd()
print(current_folder)
```

Example output:

```text
C:\Users\Alex\python-practice
```

If this is your current working directory, `Path("logs/application.log")` refers to a file inside the `logs` folder under `python-practice`.

## 4. Windows paths and Linux paths

| Operating system | Example |
|---|---|
| Windows | `C:\Users\Alex\logs\app.log` |
| Linux | `/home/alex/logs/app.log` |

Windows commonly uses `\`, while Linux commonly uses `/`.

Backslashes can be confusing in normal Python strings because Python uses them for special characters such as `\n` (new line) and `\t` (tab).

For example:

```python
path = "C:\new\test.txt"
```

Python may interpret parts of this path as special characters.

A raw string can help:

```python
path = r"C:\new\test.txt"
```

For most Python file operations, using `pathlib` is a convenient approach.

## 5. Building paths with pathlib

`pathlib` is a Python module for working with file and folder paths. It helps Python handle path formatting for the operating system.

```python
from pathlib import Path

folder = Path("logs")
file_path = folder / "application.log"

print(file_path)
```

The `/` operator joins path parts. It is not performing division.

Example output on Windows:

```text
logs\application.log
```

Example output on Linux:

```text
logs/application.log
```

Another example:

```python
from pathlib import Path

reports_folder = Path("reports")
report_file = reports_folder / "error_report.txt"

print(report_file)
```

This creates a path object pointing to `error_report.txt` inside `reports`. It does not create the folder or file.

### Useful pathlib methods

| Method | Purpose |
|---|---|
| `Path.cwd()` | Get the current working directory |
| `Path.exists()` | Check whether a path exists |
| `Path.is_file()` | Check whether a path is a file |
| `Path.is_dir()` | Check whether a path is a folder |
| `Path.mkdir()` | Create a folder |
| `Path.iterdir()` | List items inside a folder |
| `Path.rename()` | Rename or move a path |
| `Path.unlink()` | Remove a file |

### Practice

```python
from pathlib import Path

base_folder = Path("devops-practice")
log_folder = base_folder / "logs"
log_file = log_folder / "application.log"

print("Base folder:", base_folder)
print("Log folder:", log_folder)
print("Log file:", log_file)
```

**Remember:** These lines create path objects only. They do not create any folders or files.

### Check your understanding

1. What does a file path tell us?
2. What is the difference between an absolute path and a relative path?
3. What is the current working directory?
4. Why is `pathlib` useful when working on Windows and Linux?

---