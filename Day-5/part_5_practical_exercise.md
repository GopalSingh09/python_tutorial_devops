# Part 4: Practical Exercise: Application Configuration and Log Scanner

In this exercise, you will use JSON, YAML and regex together.

## Task A: Create an application configuration in JSON

Create `config.json`:

```json
{
    "app": "inventory-service",
    "environment": "development",
    "replicas": 2,
    "enabled": true
}
```

## Task B: Read the JSON configuration

Create `read_config.py`:

```python
# Import the JSON module to read the configuration file.
import json

# Open config.json in read mode.
with open("config.json", "r", encoding="utf-8") as file:
    # Convert the JSON file content into a Python dictionary.
    config = json.load(file)

# Print the application name.
print("Application:", config["app"])

# Print the environment.
print("Environment:", config["environment"])

# Print the number of replicas.
print("Replicas:", config["replicas"])
```

## Task C: Create the same configuration in YAML

Create `config.yaml`:

```yaml
# Store the application name.
app: inventory-service

# Store the environment name.
environment: development

# Store the number of replicas.
replicas: 2

# Store whether the application is enabled.
enabled: true
```

## Task D: Read the YAML configuration

Install PyYAML if it is not already installed:

```bash
python -m pip install pyyaml
```

Create `read_yaml.py`:

```python
# Import PyYAML to read the YAML configuration.
import yaml

# Open config.yaml in read mode.
with open("config.yaml", "r", encoding="utf-8") as file:
    # Safely convert the YAML content into Python objects.
    config = yaml.safe_load(file)

# Print the application name.
print("Application:", config["app"])

# Print the environment.
print("Environment:", config["environment"])

# Print the number of replicas.
print("Replicas:", config["replicas"])
```

## Task E: Scan a log file using regex

Create `application.log` with these sample lines:

```text
2026-12-17 INFO Application started
2026-12-17 ERROR Database connection failed
2026-12-18 WARNING High memory usage
2026-12-18 ERROR Payment service unavailable
2026-12-19 INFO Application stopped
```

Create `scan_logs.py`:

```python
# Import the regex module to search for patterns in log text.
import re

# Create a list to store lines containing ERROR.
error_lines = []

# Create a list to store date strings found in the log.
dates = []

# Open the log file in read mode.
with open("application.log", "r", encoding="utf-8") as file:
    # Read the log file one line at a time.
    for line in file:
        # Check whether the current line contains the word ERROR.
        if re.search(r"ERROR", line):
            # Add the error line without its ending newline.
            error_lines.append(line.strip())

        # Find date strings in YYYY-MM-DD format on this line.
        date_matches = re.findall(r"\d{4}-\d{2}-\d{2}", line)

        # Add every date found on this line to the dates list.
        dates.extend(date_matches)

# Print a heading before the error lines.
print("Error lines:")

# Loop through each saved error line.
for error_line in error_lines:
    # Print the current error line.
    print(error_line)

# Print a heading before the dates.
print("\nDates found:")

# Loop through each date found in the log.
for date in dates:
    # Print the current date.
    print(date)
```

Example output:

```text
Error lines:
2026-12-17 ERROR Database connection failed
2026-12-18 ERROR Payment service unavailable

Dates found:
2026-12-17
2026-12-17
2026-12-18
2026-12-18
2026-12-19
```

A date appears once for every log line containing it. To remove duplicates while keeping the first-seen order:

```python
# Convert the list into a dictionary to remove duplicates while keeping insertion order.
unique_dates = list(dict.fromkeys(dates))

# Print the unique dates.
print(unique_dates)
```

---
