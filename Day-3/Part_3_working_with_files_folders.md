# Part 3: Working with Files and Folders

DevOps scripts often need to check whether files exist, create folders, list folder contents or copy backup files.

## 1. Check whether a path exists

Use `exists()`:

```python
from pathlib import Path

path = Path("application.log")

if path.exists():
    print("Path found.")
else:
    print("Path not found.")
```

This checks whether the path exists. It does not tell us whether the path is a file or a folder.

## 2. Check whether a path is a file or folder

Use `is_file()`:

```python
from pathlib import Path

path = Path("application.log")

if path.is_file():
    print("This is a file.")
else:
    print("This is not a file.")
```

Use `is_dir()` to check for a directory (folder):

```python
from pathlib import Path

path = Path("logs")

if path.is_dir():
    print("This is a folder.")
else:
    print("This is not a folder.")
```

## 3. List items inside a folder

Use `iterdir()`:

```python
from pathlib import Path

folder = Path(".")

for item in folder.iterdir():
    print(item)
```

`Path(".")` means the current working directory.

You can print files and folders separately:

```python
from pathlib import Path

folder = Path(".")

for item in folder.iterdir():
    if item.is_file():
        print("File:", item.name)
    elif item.is_dir():
        print("Folder:", item.name)
```

The `.name` property gives the final file or folder name.

## 4. Create a folder

Use `mkdir()`:

```python
from pathlib import Path

folder = Path("logs")
folder.mkdir()

print("Logs folder created.")
```

If the folder already exists, this can raise `FileExistsError`.

Use `exist_ok=True` to continue if it already exists:

```python
from pathlib import Path

folder = Path("logs")
folder.mkdir(exist_ok=True)

print("Logs folder is ready.")
```

Use `parents=True` when missing parent folders should also be created:

```python
from pathlib import Path

folder = Path("project/reports/daily")
folder.mkdir(parents=True, exist_ok=True)
```

## 5. Rename a file

Use `rename()`:

```python
from pathlib import Path

old_file = Path("old_report.txt")
new_file = Path("new_report.txt")

if old_file.exists():
    old_file.rename(new_file)
    print("File renamed.")
else:
    print("File not found.")
```

The new path can be in another folder, so `rename()` can also move a path.

Check the destination before renaming if an existing file must not be replaced. Exact replacement behaviour can depend on the operating system.

## 6. Remove a file

Use `unlink()`:

```python
from pathlib import Path

file_path = Path("temporary.txt")

if file_path.is_file():
    file_path.unlink()
    print("File removed.")
else:
    print("File not found.")
```

**Be careful:** Removing a file can permanently delete it. Check that the path is correct before running removal code.

`unlink()` is for files, not non-empty folders.

## 7. Copy a file with shutil

The `shutil` module provides operations for copying files and folders.

Use `copy2()` to copy a file. It also attempts to preserve metadata such as modification time.

```python
from pathlib import Path
import shutil

source = Path("application.log")
destination = Path("backup_application.log")

if source.is_file():
    shutil.copy2(source, destination)
    print("Backup copy created.")
else:
    print("Source file not found.")
```

The source file must exist.

## 8. Copy a folder

Use `copytree()`:

```python
from pathlib import Path
import shutil

source_folder = Path("logs")
backup_folder = Path("logs_backup")

if source_folder.is_dir():
    shutil.copytree(source_folder, backup_folder)
    print("Folder copied.")
else:
    print("Source folder not found.")
```

By default, the destination folder should not already exist.

To copy into an existing destination folder, use `dirs_exist_ok=True`:

```python
shutil.copytree(
    source_folder,
    backup_folder,
    dirs_exist_ok=True
)
```

Use this carefully because files with matching names in the destination may be overwritten.

## 9. File permissions

**Permissions** are rules that control what a user or program can do with a file or folder.

Common permission actions are:

- **Read:** Open and view file content.
- **Write:** Change or add file content.
- **Execute:** Run a program or script, where applicable.

A script may not be allowed to:
- Read a protected log file.
- Create a folder inside a system directory.
- Change a file owned by another user.

Python may raise an error such as:

```text
PermissionError
```

A file may exist but still be inaccessible. Do not assume that every file-access problem means the file is missing.

Example:

```python
from pathlib import Path

file_path = Path("protected.log")

try:
    with file_path.open("r", encoding="utf-8") as file:
        print(file.read())

except FileNotFoundError:
    print("File was not found.")

except PermissionError:
    print("You do not have permission to read this file.")
```

### Common mistakes

- Calling `mkdir()` without considering that the folder may already exist.
- Copying a folder to a destination that already exists without using `dirs_exist_ok=True`.
- Using `unlink()` on a folder.
- Deleting or overwriting the wrong file because of an incorrect path.
- Treating a permission problem as a missing-file problem.

### Practice

1. Create a folder named `practice_files`.
2. Create `sample.txt` inside it.
3. Check whether the file exists.
4. Check whether it is a file.
5. List the items inside `practice_files`.
6. Copy `sample.txt` to `sample_backup.txt`.
7. Rename the backup to `sample_copy.txt`.
8. Remove `sample_copy.txt` after checking that it is the correct file.

### Check your understanding

1. What is the difference between `exists()`, `is_file()` and `is_dir()`?
2. What does `mkdir(exist_ok=True)` do?
3. Which module can copy files and folders?
4. What does `PermissionError` usually mean?
5. Why should you be careful when using `unlink()`?

---