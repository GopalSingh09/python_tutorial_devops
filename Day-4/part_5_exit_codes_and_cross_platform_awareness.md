# Part 5: Exit Codes and Cross-Platform Awareness

## 1. Return an exit code from Python

Python provides `sys.exit()` to stop a script and return an exit code.

```python
import sys

print("Task completed successfully.")
sys.exit(0)
```

`0` normally means success.

For a failed task:

```python
import sys

print("Required file was not found.")
sys.exit(1)
```

`1` indicates failure. A tool can use other non-zero values for different failure conditions, but it should document their meanings.

## 2. Make a script fail when a file is missing

Create `check_file.py`:

```python
import sys
from pathlib import Path

file_path = Path("settings.json")

if not file_path.exists():
    print("Error: settings.json was not found.")
    sys.exit(1)

print("Settings file found.")
sys.exit(0)
```

Run:

```bash
python check_file.py
```

If the file exists, the script returns `0`. If it is missing, the script returns `1`.

## 3. Check an exit code in the terminal

In Windows PowerShell, after running a command:

```powershell
$LASTEXITCODE
```

In a Linux terminal:

```bash
echo $?
```

These display the exit code of the most recently executed external command in the respective shell.

## 4. Why exit codes matter in CI/CD

Imagine a pipeline with these steps:

1. Install dependencies.
2. Run tests.
3. Build the application.
4. Deploy the application.

If the test script returns `0`, the pipeline can continue.

If it returns a non-zero code, the pipeline can mark the step as failed and stop later steps, depending on the pipeline configuration.

Scripts should return meaningful exit codes instead of always reporting success.

## 5. Cross-platform awareness

Python runs on Windows, Linux and macOS, but operating-system commands are not always the same.

| Task | Windows PowerShell | Linux |
|---|---|---|
| List files | `Get-ChildItem` | `ls` |
| Show current folder | `Get-Location` | `pwd` |
| Create a folder | `New-Item -ItemType Directory logs` | `mkdir logs` |

Do not assume that a Linux command will work in Windows PowerShell or that a PowerShell command will work in a Linux terminal.

## 6. Prefer Python libraries for file operations

If your goal is to create a folder, you do not need to run an operating-system command.

```python
from pathlib import Path

Path("logs").mkdir(exist_ok=True)
```

This is generally more portable than using a different folder-creation command for each operating system.

Use `subprocess` when you need to run another program or command-line tool.

### Check your understanding

1. What does `sys.exit(0)` mean?
2. What does `sys.exit(1)` normally mean?
3. Why do CI/CD pipelines care about exit codes?
4. Why might the same terminal command not work on Windows and Linux?
5. Why is `pathlib` often better than a shell command for basic file operations?

---