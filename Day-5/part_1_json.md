# Module 5: JSON, YAML and Regular Expressions

## Learning goal

DevOps tools often read configuration files and process log data. In this module, you will learn to read and write JSON and YAML files, and use regular expressions (regex) to find patterns in text.

You will practise reading and writing JSON, understanding YAML structure, using PyYAML, and finding text, numbers, dates and IP-like strings in logs.

**Code-reading note:** Important Python lines include comments explaining what they do. Comments help people understand code. Python does not execute comments.

---

# Part 1: JSON

## 1. What is JSON?

**JSON** stands for **JavaScript Object Notation**. It is a text format used to store and exchange structured data. Applications, APIs and DevOps tools commonly use JSON for configuration. JSON files usually use the `.json` extension.

```json
{
    "app": "payment-service",
    "environment": "development",
    "replicas": 2
}
```

This object contains three key-value pairs: `app` stores the application name, `environment` stores the environment, and `replicas` stores the number of application instances.

## 2. JSON data types

| Type | Example | Meaning |
|---|---|---|
| Object | `{"app": "payment-service"}` | Collection of key-value pairs |
| Array | `["web", "database"]` | Ordered list |
| String | `"development"` | Text |
| Number | `2` or `3.5` | Integer or decimal |
| Boolean | `true` or `false` | True or false |
| Null | `null` | No value |

JSON rules:
- Strings and object keys use double quotes.
- Items are separated by commas.
- JSON uses lowercase `true`, `false` and `null`.
- JSON does not support comments.
- Do not add a comma after the final item.

Valid JSON:

```json
{
    "app": "inventory-service",
    "enabled": true,
    "replicas": 3,
    "owner": null,
    "regions": ["delhi", "mumbai"]
}
```

Invalid JSON:

```text
{
    'app': 'inventory-service',
}
```

This is invalid because JSON requires double quotes and does not allow the final trailing comma.

## 3. Python dictionaries and JSON objects

A Python dictionary and a JSON object look similar, but they are not the same. A Python dictionary is a Python data structure. JSON is text that can be stored in a file or sent between systems.

```python
# Create a Python dictionary containing application settings.
config = {
    "app": "payment-service",  # Store the application name.
    "environment": "development",  # Store the environment name.
    "replicas": 2  # Store the number of application instances.
}

# Print the dictionary.
print(config)
```

## 4. Read JSON from a file using json.load()

The `json` module is included with Python. You do not need to install it.

Suppose `config.json` contains:

```json
{
    "app": "payment-service",
    "environment": "development",
    "replicas": 2
}
```

Read it with Python:

```python
# Import Python's built-in JSON module.
import json

# Open config.json in read mode using UTF-8 text encoding.
with open("config.json", "r", encoding="utf-8") as file:
    # Read JSON from the file and convert it into a Python object.
    config = json.load(file)

# Print the complete configuration dictionary.
print(config)

# Read and print the value stored under the "app" key.
print("Application:", config["app"])

# Read and print the value stored under the "environment" key.
print("Environment:", config["environment"])

# Read and print the value stored under the "replicas" key.
print("Replicas:", config["replicas"])
```

`json.load()` reads JSON from an opened file and converts it into Python objects.

| JSON value | Python value |
|---|---|
| Object | Dictionary (`dict`) |
| Array | List (`list`) |
| String | String (`str`) |
| Number | Integer (`int`) or float (`float`) |
| `true` | `True` |
| `false` | `False` |
| `null` | `None` |

## 5. Read JSON text using json.loads()

- `json.load()` reads JSON from a file.
- `json.loads()` reads JSON from a Python string.

```python
# Import the JSON module.
import json

# Store JSON-formatted text inside a Python string.
json_text = '{"app": "payment-service", "replicas": 2}'

# Convert the JSON string into a Python dictionary.
config = json.loads(json_text)

# Print the application name from the dictionary.
print(config["app"])
```

Output:

```text
payment-service
```

The `s` in `loads` is a useful reminder that it works with a string.

## 6. Write JSON to a file using json.dump()

Use `json.dump()` to write a Python object into a JSON file.

```python
# Import the JSON module.
import json

# Create a dictionary containing application settings.
config = {
    "app": "payment-service",  # Store the application name.
    "environment": "development",  # Store the environment.
    "replicas": 2  # Store the number of instances.
}

# Open config.json in write mode. Existing content will be replaced.
with open("config.json", "w", encoding="utf-8") as file:
    # Convert the dictionary to JSON and write it into the file.
    # indent=4 makes the saved JSON easier for people to read.
    json.dump(config, file, indent=4)

# Print a confirmation message.
print("Configuration saved.")
```

The file will contain:

```json
{
    "app": "payment-service",
    "environment": "development",
    "replicas": 2
}
```

**Important:** `"w"` mode replaces existing file content. Be careful when writing configuration files.

## 7. Convert Python data to JSON text using json.dumps()

Use `json.dumps()` when you want JSON text as a string instead of writing directly to a file.

```python
# Import the JSON module.
import json

# Create a Python dictionary.
config = {
    "app": "payment-service",  # Store the application name.
    "replicas": 2  # Store the number of instances.
}

# Convert the dictionary into a JSON-formatted string.
json_text = json.dumps(config, indent=4)

# Print the JSON string.
print(json_text)
```

Remember:

| Function | Purpose |
|---|---|
| `json.load(file)` | Read JSON from a file |
| `json.loads(text)` | Read JSON from a string |
| `json.dump(data, file)` | Write JSON to a file |
| `json.dumps(data)` | Convert Python data into a JSON string |

## 8. Access nested JSON values

JSON objects can contain other objects and arrays.

Example `config.json`:

```json
{
    "app": "payment-service",
    "environment": "production",
    "database": {
        "host": "db.example.local",
        "port": 5432
    },
    "replicas": [2, 3, 4]
}
```

```python
# Import the JSON module.
import json

# Open the configuration file in read mode.
with open("config.json", "r", encoding="utf-8") as file:
    # Convert the JSON content into a Python dictionary.
    config = json.load(file)

# Access the nested database dictionary and read its host.
print("Database host:", config["database"]["host"])

# Access the nested database dictionary and read its port.
print("Database port:", config["database"]["port"])

# Read the first item from the replicas list. List indexes start at zero.
print("First replica count:", config["replicas"][0])
```

Follow dictionary keys to access nested values. Use an index to access a list item. List indexes start at `0`.

## 9. Handle invalid JSON

Invalid JSON may contain missing commas, extra commas, incorrect quotation marks or missing brackets. Python raises `json.JSONDecodeError` when it cannot decode JSON text.

```python
# Import the JSON module.
import json

# Store invalid JSON text. The extra comma makes it invalid.
json_text = '{"app": "payment-service",}'

try:
    # Try to convert the JSON text into a Python object.
    config = json.loads(json_text)

    # This line runs if the JSON is valid.
    print(config)

except json.JSONDecodeError:
    # This block runs if Python cannot understand the JSON.
    print("The JSON data is invalid.")
```

### Common JSON mistakes

- Using single quotes instead of double quotes in JSON.
- Writing `True` instead of `true` in a JSON file.
- Writing `None` instead of `null` in a JSON file.
- Adding a comma after the final item.
- Accessing a key that does not exist.
- Forgetting that `"w"` mode replaces existing content.

### Check your understanding

1. What is JSON used for?
2. What is the difference between a JSON object and an array?
3. What is the difference between `json.load()` and `json.loads()`?
4. What is the difference between `json.dump()` and `json.dumps()`?
5. How do you access a nested value?
6. Which exception can be raised when JSON is invalid?

---
