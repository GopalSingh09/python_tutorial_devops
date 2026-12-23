# Part 5: Practical Exercise: Create an Error Report

In this exercise, you will use paths, folders, file reading, file writing and environment variables together.

## Task

Create a folder named `logs`.

Inside it, create a file named `application.log` containing:

```text
INFO Application started
INFO Database connection successful
WARNING High memory usage detected
ERROR Database connection failed
INFO Retrying database connection
ERROR Unable to connect to payment service
INFO Application stopped
```

Your program should:

1. Check whether the log file exists.
2. Read the file.
3. Print every line.
4. Find only the lines containing `ERROR`.
5. Create a folder named `reports`.
6. Save the matching lines in `reports/error_report.txt`.
7. Read the environment variable `APP_ENV`.
8. Use `development` as the default if `APP_ENV` is missing.

## Example solution

```python
from pathlib import Path
import os

# Create paths
logs_folder = Path("logs")
log_file = logs_folder / "application.log"

reports_folder = Path("reports")
report_file = reports_folder / "error_report.txt"

# Create the logs folder if it does not exist
logs_folder.mkdir(exist_ok=True)

# Create a sample log file if it does not exist
if not log_file.exists():
    sample_logs = [
        "INFO Application started\n",
        "INFO Database connection successful\n",
        "WARNING High memory usage detected\n",
        "ERROR Database connection failed\n",
        "INFO Retrying database connection\n",
        "ERROR Unable to connect to payment service\n",
        "INFO Application stopped\n"
    ]

    with log_file.open("w", encoding="utf-8") as file:
        file.writelines(sample_logs)

# Read the log file and find errors
error_lines = []

if log_file.is_file():
    with log_file.open("r", encoding="utf-8") as file:
        print("All log lines:")

        for line in file:
            print(line.strip())

            if "ERROR" in line:
                error_lines.append(line)
else:
    print("Log file was not found.")

# Create the reports folder
reports_folder.mkdir(exist_ok=True)

# Save error lines in the report
with report_file.open("w", encoding="utf-8") as file:
    file.writelines(error_lines)

print("\nError report saved to:", report_file)

# Read an environment variable
app_env = os.getenv("APP_ENV", "development")

print("Application environment:", app_env)
```

## Example output

The exact output depends on the files and environment variables on your computer. It should look similar to:

```text
All log lines:
INFO Application started
INFO Database connection successful
WARNING High memory usage detected
ERROR Database connection failed
INFO Retrying database connection
ERROR Unable to connect to payment service
INFO Application stopped

Error report saved to: reports/error_report.txt
Application environment: development
```

The report file should contain:

```text
ERROR Database connection failed
ERROR Unable to connect to payment service
```

## Understand the important parts

**Creating paths**

```python
logs_folder = Path("logs")
log_file = logs_folder / "application.log"
```

These lines describe the locations. They do not create the folder or file.

**Creating the folder**

```python
logs_folder.mkdir(exist_ok=True)
```

This creates the folder if it is missing. If it already exists, the program continues.

**Reading the log file**

```python
with log_file.open("r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

The program reads and prints one line at a time.

**Finding errors**

```python
if "ERROR" in line:
    error_lines.append(line)
```

The program checks whether `ERROR` appears in the current line. If it does, the line is added to a list.

**Saving the report**

```python
with report_file.open("w", encoding="utf-8") as file:
    file.writelines(error_lines)
```

The program writes the matching lines into the report. Remember that `"w"` replaces old report content if the file already exists.

---