# Part 3: Reading Basic Command-Line Arguments with sys.argv

## 1. What is sys.argv?

The `sys` module provides access to information about the Python program. `sys.argv` is a list containing the command-line arguments passed to the script.

Create `greet.py`:

```python
import sys

print(sys.argv)
```

Run:

```bash
python greet.py Alex
```

Example output:

```text
['greet.py', 'Alex']
```

The first item is usually the script name. The next items are the arguments.

## 2. Read an argument

You can access the name at index `1`:

```python
import sys

name = sys.argv[1]
print("Hello", name)
```

Run:

```bash
python greet.py Alex
```

Output:

```text
Hello Alex
```

## 3. Handle a missing argument

If someone runs `python greet.py` without a name, `sys.argv[1]` does not exist and Python raises `IndexError`.

Check the number of arguments first:

```python
import sys

if len(sys.argv) < 2:
    print("Please provide a name.")
else:
    name = sys.argv[1]
    print("Hello", name)
```

`sys.argv` is useful for learning how arguments reach a script. For tools with several options, `argparse` is usually easier to manage.

### Check your understanding

1. What is `sys.argv`?
2. Why can accessing `sys.argv[1]` cause an error?
3. What is the first item in `sys.argv` usually?

---
