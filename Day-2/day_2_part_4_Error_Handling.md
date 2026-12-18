# Part 4: Error Handling – `try`, `except`, `else`, and `finally`

## 1. What Is an Error or Exception?

An error is a problem that prevents code from working as expected.

For example:

- A script tries to open a file that does not exist.
- A user enters text when a number is expected.
- A dictionary key is missing.
- A script does not have permission to access a file.

Python reports many runtime problems using **exceptions**.

If an exception is not handled, the program may stop and display a traceback. A traceback is Python's report showing where the error happened.

Error handling allows a program to respond to expected problems in a controlled way.

In DevOps, this is important because automation scripts often interact with files, servers, APIs, and cloud resources. These operations can fail for reasons outside the script's control.

## 2. Common Python Exceptions

| Exception | What it usually means |
|---|---|
| `FileNotFoundError` | The requested file or path could not be found. |
| `ValueError` | A value has the correct general type but is not suitable for the requested operation or conversion. |
| `KeyError` | A requested dictionary key does not exist. |
| `PermissionError` | The program does not have permission to perform an operation. |
| `TypeError` | An operation or function received an unsuitable type of value. |
| `ZeroDivisionError` | A number was divided by zero. |

### 2.1 `FileNotFoundError`

```python
file = open("missing_file.txt", "r")
```

If the file does not exist at the specified path, Python raises `FileNotFoundError`.

### 2.2 `ValueError`

```python
number = int("hello")
```

The text `"hello"` cannot be converted into an integer, so Python raises `ValueError`.

### 2.3 `KeyError`

```python
server = {
    "name": "web-01",
    "status": "running"
}

print(server["owner"])
```

The key `"owner"` does not exist, so Python raises `KeyError`.

### 2.4 `PermissionError`

A program may raise `PermissionError` if it tries to read, write, or modify a file or directory without the required permission.

For example, a script may attempt to write to a protected system directory.

## 3. The `try` and `except` Blocks

Use `try` and `except` to handle an exception.

- Put the code that may fail inside `try`.
- Put the response to a specific error inside `except`.

Syntax:

```python
try:
    # Code that may raise an exception
except SomeException:
    # What to do if that exception occurs
```

Example:

```python
try:
    number = int(input("Enter a number: "))
    print("You entered:", number)
except ValueError:
    print("Please enter a valid whole number.")
```

If the user enters `25`, the conversion succeeds.

If the user enters `"hello"`, Python raises `ValueError`, and the `except` block displays a useful message instead of allowing the exception to terminate the script.

## 4. Handling Different Exceptions

You can use separate `except` blocks for different types of errors.

```python
try:
    server_count = int(input("Enter server count: "))
    print("Server count:", server_count)

except ValueError:
    print("Error: Please enter a valid number.")

except KeyboardInterrupt:
    print("Program interrupted by the user.")
```

Each `except` block handles a different exception type.

You can also handle more than one exception in a single block when the response should be the same:

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(result)

except (ValueError, ZeroDivisionError):
    print("Please enter a valid non-zero number.")
```

## 5. The `else` Block

An `else` block runs only when the `try` block completes without raising an exception.

```python
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid number.")

else:
    print("Conversion successful.")
    print("Number:", number)
```

If the user enters a valid integer, the `else` block runs.

If conversion fails, the `except` block runs instead.

## 6. The `finally` Block

A `finally` block runs whether an exception occurred or not, as the program leaves the `try` statement.

It is commonly used for cleanup actions, such as closing a resource.

```python
try:
    print("Starting operation.")
    result = 10 / 2
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Operation finished.")
```

Output:

```text
Starting operation.
Result: 5.0
Operation finished.
```

If the division were by zero, the `finally` message would still run.

## 7. A Complete `try`, `except`, `else`, and `finally` Example

```python
try:
    server_count = int(input("Enter the number of servers: "))

except ValueError:
    print("Error: Please enter a whole number.")

else:
    print("Server count accepted:", server_count)

finally:
    print("Server count check completed.")
```

The blocks have different jobs:

| Block | Purpose |
|---|---|
| `try` | Runs the code that may fail |
| `except` | Handles a matching exception |
| `else` | Runs if no exception occurred in `try` |
| `finally` | Runs when leaving the `try` statement, whether an exception occurred or not |

## 8. A DevOps Example: Reading a Configuration File

A script may need to read a configuration file. The file might be missing or inaccessible.

```python
try:
    with open("config.txt", "r") as file:
        content = file.read()

except FileNotFoundError:
    print("Error: Configuration file was not found.")

except PermissionError:
    print("Error: Permission denied while reading the file.")

else:
    print("Configuration loaded successfully.")
    print(content)

finally:
    print("Configuration check completed.")
```

This example handles two expected file access problems separately.

The `with` statement manages the file resource and closes it automatically when the block ends. The `finally` block here is used to display a completion message.

## 9. Do Not Hide Every Error

Avoid using a broad, empty `except` block:

```python
try:
    # Some operation
    pass
except:
    pass
```

This is a bad practice because:

- It hides the real problem.
- It makes debugging difficult.
- The script may appear to succeed when an important operation failed.
- It can hide unexpected exceptions that should be investigated.

Prefer handling specific exceptions:

```python
try:
    number = int("hello")

except ValueError as error:
    print("Could not convert the value:", error)
```

The `as error` part stores the exception object in a variable so that its message can be displayed or logged.

Do not catch an exception unless you can handle it meaningfully or add useful context before passing it onward.

## 10. Common Mistakes

- Putting code that may fail outside the `try` block.
- Handling the wrong exception type.
- Using an empty `except` that hides errors.
- Forgetting indentation inside `try`, `except`, `else`, or `finally`.
- Assuming `else` runs when an exception occurs. It does not.
- Assuming `finally` runs only when an error occurs. It runs when leaving the `try` statement in both success and exception cases.

## 11. Practice Exercises

### Exercise 1: Number conversion

Ask the user to enter a number. Convert it to an integer and handle `ValueError` if the input is invalid.

### Exercise 2: Dictionary key

Create a dictionary containing server details. Try to access a key that does not exist and handle `KeyError`.

### Exercise 3: Read a file

Try to open a file called `servers.txt`. If it does not exist, display a useful message using `FileNotFoundError`.

### Exercise 4: Division

Ask the user for two numbers and divide the first by the second. Handle invalid input and division by zero.

### Exercise 5: `else` and `finally`

Create a program that asks for a server count, converts it to an integer, and uses `else` to display the accepted value. Use `finally` to display a completion message.

### Exercise 6: Multiple file errors

Write a small file-reading script that handles `FileNotFoundError` and `PermissionError` separately.

## 12. Quick Recap

- An exception is a runtime problem that interrupts normal execution.
- `try` contains code that may fail.
- `except` handles a matching exception.
- `else` runs when the `try` block completes without an exception.
- `finally` runs when leaving the `try` statement.
- Common exceptions include `FileNotFoundError`, `ValueError`, `KeyError`, and `PermissionError`.
- Handle specific exceptions and do not silently hide errors.

**Key takeaway:** Error handling helps automation scripts respond to expected problems clearly and safely instead of stopping with an unexplained failure.
