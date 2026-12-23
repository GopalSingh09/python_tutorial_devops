# Part 2: Reading and Writing Files

Python can read information from files and save information into files. For example, a script can read an application log and save error messages into a report.

## 1. Opening a file

Python provides the `open()` function.

```python
file = open("notes.txt", "r", encoding="utf-8")
```

This opens `notes.txt` in read mode. When you open a file this way, you are responsible for closing it.

A better approach for normal file work is `with open(...)`:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
```

The `with` statement automatically closes the file when the indented block finishes, even if an error occurs inside the block.

## 2. File modes

A **file mode** tells Python what you want to do with a file.

| Mode | Meaning |
|---|---|
| `"r"` | Read an existing file |
| `"w"` | Write to a file. Creates it if missing, but replaces existing content |
| `"a"` | Add content to the end. Creates the file if missing |

### Read mode: `"r"`

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

If the file does not exist, Python normally raises `FileNotFoundError`.

### Write mode: `"w"`

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Python is useful for DevOps.")
```

**Important:** If the file already contains information, `"w"` replaces the old content. Be careful when using it on important files.

### Append mode: `"a"`

```python
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("\nThis is another line.")
```

Append mode adds content at the end instead of replacing the existing content. The `\n` starts the new text on another line.

## 3. Different ways to read a file

Suppose `servers.txt` contains:

```text
web-server-01
web-server-02
database-server-01
```

### Read the complete file

```python
with open("servers.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

`read()` returns the file content as one string.

### Read all lines into a list

```python
with open("servers.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

print(lines)
```

`readlines()` returns a list, with each line as an item.

### Read one line at a time

```python
with open("servers.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

`strip()` removes whitespace from the beginning and end of a string, including the new-line character at the end of a line.

Reading one line at a time is useful for large log files because you do not need to load the entire file into memory at once.

## 4. Writing multiple lines

```python
with open("servers.txt", "w", encoding="utf-8") as file:
    file.write("web-server-01\n")
    file.write("web-server-02\n")
    file.write("database-server-01\n")
```

You can also use `writelines()`:

```python
servers = [
    "web-server-01\n",
    "web-server-02\n",
    "database-server-01\n"
]

with open("servers.txt", "w", encoding="utf-8") as file:
    file.writelines(servers)
```

`writelines()` does not automatically add new-line characters. Add `\n` to each string when you want separate lines.

## 5. Opening a file with pathlib

You can open a file using a `Path` object too:

```python
from pathlib import Path

file_path = Path("notes.txt")

with file_path.open("r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

### Common mistakes

- Forgetting to close a file. Use `with` so Python closes it automatically.
- Using `"w"` when you meant to add content. Use `"a"` to append.
- Forgetting `\n` when writing separate lines.
- Trying to read a file that does not exist. Check the path or handle `FileNotFoundError`.

### Practice

1. Create `practice.txt`.
2. Write your name and one sentence about Python.
3. Read the file and print its content.
4. Append another sentence.
5. Read the file again. Check that the old content is still present.

### Check your understanding

1. What does `"r"` mean?
2. What happens when you use `"w"` on an existing file?
3. Which mode adds content to the end?
4. Why is `with open(...)` useful?
5. What does `strip()` do?

---
