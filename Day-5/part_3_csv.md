# Part 2: Short Notes on Working with CSV in Python

## 1. What does a CSV file look like?

Example `servers.csv`:

```csv
name,ip_address,status
web-server-01,192.168.1.10,active
web-server-02,192.168.1.11,active
database-server-01,192.168.1.20,maintenance
```

The first row contains the column names, called **headers**. Each following row contains one record.

## 2. Import the csv module

Python includes the `csv` module. No installation is required.

```python
# Import Python's built-in CSV module.
import csv
```

## 3. Read CSV using csv.reader()

`csv.reader()` reads each row as a list.

```python
# Import the built-in CSV module.
import csv

# Open the CSV file in read mode using UTF-8 encoding.
# newline="" lets the csv module handle line endings correctly.
with open("servers.csv", "r", encoding="utf-8", newline="") as file:
    # Create a reader that reads the CSV file row by row.
    reader = csv.reader(file)

    # Loop through every row in the CSV file.
    for row in reader:
        # Print the current row as a list of values.
        print(row)
```

Example output:

```text
['name', 'ip_address', 'status']
['web-server-01', '192.168.1.10', 'active']
['web-server-02', '192.168.1.11', 'active']
['database-server-01', '192.168.1.20', 'maintenance']
```

## 4. Read CSV using csv.DictReader()

`csv.DictReader()` uses the header row as dictionary keys. This lets you access values by column name.

```python
# Import the built-in CSV module.
import csv

# Open the CSV file in read mode.
with open("servers.csv", "r", encoding="utf-8", newline="") as file:
    # Read each row as a dictionary using the CSV header names.
    reader = csv.DictReader(file)

    # Loop through each server record.
    for row in reader:
        # Read the server name using the "name" column.
        print("Server:", row["name"])

        # Read the server IP address using the "ip_address" column.
        print("IP address:", row["ip_address"])

        # Read the server status using the "status" column.
        print("Status:", row["status"])

        # Print a blank line to separate server records.
        print()
```

## 5. Write CSV using csv.writer()

`csv.writer()` writes rows from lists.

```python
# Import the built-in CSV module.
import csv

# Open a new CSV file in write mode. Existing content will be replaced.
with open("new_servers.csv", "w", encoding="utf-8", newline="") as file:
    # Create a writer that writes CSV rows into the file.
    writer = csv.writer(file)

    # Write the column names as the first row.
    writer.writerow(["name", "ip_address", "status"])

    # Write the first server record.
    writer.writerow(["web-server-01", "192.168.1.10", "active"])

    # Write the second server record.
    writer.writerow(["web-server-02", "192.168.1.11", "active"])
```

## 6. Write CSV using csv.DictWriter()

`csv.DictWriter()` writes dictionary values using named columns.

```python
# Import the built-in CSV module.
import csv

# Define the column names and their order.
fieldnames = ["name", "ip_address", "status"]

# Open the report in write mode. Existing content will be replaced.
with open("server_report.csv", "w", encoding="utf-8", newline="") as file:
    # Create a writer that maps dictionary keys to CSV columns.
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    # Write the column names as the first row.
    writer.writeheader()

    # Write one server record using a dictionary.
    writer.writerow({
        "name": "web-server-01",
        "ip_address": "192.168.1.10",
        "status": "active"
    })

    # Write another server record.
    writer.writerow({
        "name": "database-server-01",
        "ip_address": "192.168.1.20",
        "status": "maintenance"
    })
```

## 7. CSV reminders

- The first row often contains column names.
- Each following row normally represents one record.
- `csv.reader()` returns rows as lists.
- `csv.DictReader()` returns rows as dictionaries.
- `csv.writer()` writes rows from lists.
- `csv.DictWriter()` writes rows from dictionaries.
- CSV values are read as strings. Convert values such as `"3"` to `int` when you need calculations.
- Use `newline=""` when opening CSV files with Python's `csv` module.
- The CSV module handles commas and quotation marks inside values when writing data.

---