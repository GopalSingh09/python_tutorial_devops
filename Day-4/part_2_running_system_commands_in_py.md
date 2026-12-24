# Part 2: Running System Commands from Python

## 1. The subprocess module

Python provides the `subprocess` module to start and work with other programs.

A **process** is a running instance of a program.

```python
import subprocess
```

## 2. Run a command with subprocess.run()

```python
import subprocess

result = subprocess.run(["python", "--version"])

print("Exit code:", result.returncode)
```

The command is passed as a list:
- `"python"` is the program to start.
- `"--version"` is an argument passed to that program.

`subprocess.run()` waits for the command to finish and then returns a result object.

## 3. Capture command output

By default, command output is shown in the terminal. Use `capture_output=True` to capture it inside Python.

```python
import subprocess

result = subprocess.run(
    ["python", "--version"],
    capture_output=True
)

print("Exit code:", result.returncode)
print("Output:", result.stdout)
```

Useful result attributes:

| Attribute | Meaning |
|---|---|
| `result.args` | Command and arguments that were run |
| `result.stdout` | Normal output from the command |
| `result.stderr` | Error or diagnostic output |
| `result.returncode` | Command's exit code |

## 4. Use text=True

Captured output is normally stored as bytes. `text=True` makes it available as normal text strings.

```python
import subprocess

result = subprocess.run(
    ["python", "--version"],
    capture_output=True,
    text=True
)

print("Output:", result.stdout)
print("Error output:", result.stderr)
print("Exit code:", result.returncode)
```

## 5. Understand stdout and stderr

Programs commonly have two output streams:

- **stdout:** Normal output from the program.
- **stderr:** Error or diagnostic output from the program.

Some programs write messages to `stderr` even when the command succeeds. Therefore, do not assume that every message in `stderr` means failure. Check the return code too.

You can display whichever stream contains output:

```python
output = result.stdout or result.stderr
print("Command output:", output)
```

## 6. Understand check=True

By default, a non-zero return code does not automatically cause `subprocess.run()` to raise an exception.

Use `check=True` when you want Python to raise `subprocess.CalledProcessError` if the command returns a non-zero exit code.

```python
import subprocess

try:
    result = subprocess.run(
        ["python", "--version"],
        capture_output=True,
        text=True,
        check=True
    )
    print(result.stdout or result.stderr)

except subprocess.CalledProcessError as error:
    print("The command failed.")
    print("Exit code:", error.returncode)
    print("Error output:", error.stderr)
```

Without `check=True`, you can inspect `result.returncode` yourself.

## 7. Understand timeout

Some commands take too long or stop responding. Use `timeout` to set the maximum number of seconds to wait.

```python
import subprocess

try:
    result = subprocess.run(
        ["python", "--version"],
        capture_output=True,
        text=True,
        timeout=10
    )
    print(result.stdout or result.stderr)

except subprocess.TimeoutExpired:
    print("The command took too long.")
```

Here, Python waits up to 10 seconds. If the command does not finish in time, `TimeoutExpired` is raised.

## 8. Handle a command that cannot be started

A command may fail because the program is not installed, the executable name is incorrect, or the program cannot be found.

If Python cannot start the executable, it may raise `FileNotFoundError`.

```python
import subprocess

try:
    result = subprocess.run(
        ["program-that-does-not-exist"],
        capture_output=True,
        text=True,
        timeout=10
    )
    print("Exit code:", result.returncode)

except FileNotFoundError:
    print("The command could not be found.")

except subprocess.TimeoutExpired:
    print("The command took too long.")
```

Remember the difference:

- `FileNotFoundError`: Python could not find or start the executable.
- Non-zero return code: The command started but reported failure.
- `TimeoutExpired`: The command did not finish within the allowed time.

## 9. Pass command arguments as a list

Prefer:

```python
subprocess.run(["python", "--version"])
```

Avoid building one command string when a list will work:

```python
subprocess.run("python --version", shell=True)
```

Passing a list gives Python the program name and each argument separately. This is generally safer and more predictable.

## 10. Be careful with shell=True

` shell=True` asks Python to run the command through a system shell. There are situations where shell features are needed, but do not use it unnecessarily.

**Security rule:** Never build shell commands using untrusted input.

Unsafe example:

```python
user_input = input("Enter a command: ")
subprocess.run(user_input, shell=True)
```

A user could enter shell instructions that perform unwanted actions. For normal tasks, pass a list of arguments and avoid `shell=True`.

## Demonstration: Check the Python version

```python
import subprocess

result = subprocess.run(
    ["python", "--version"],
    capture_output=True,
    text=True,
    timeout=10,
)

print("Exit code:", result.returncode)
print("Output:", result.stdout or result.stderr)
```

Example output (the version depends on your computer):

```text
Exit code: 0
Output: Python 3.x.x
```

### Check your understanding

1. What does the `subprocess` module do?
2. What does `subprocess.run()` do?
3. What is the difference between `stdout` and `stderr`?
4. Why use `capture_output=True`?
5. What does `text=True` change?
6. What happens when `check=True` and the command returns a non-zero code?
7. What does `timeout=10` mean?
8. Why is passing a list of arguments preferred?
9. Why can `shell=True` be risky with untrusted input?

---