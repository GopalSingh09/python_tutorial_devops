# Part 2: YAML

## 1. What is YAML?

**YAML** is a human-friendly text format often used for configuration. DevOps tools use YAML for application configuration, Docker Compose files, Kubernetes resource definitions and CI/CD pipeline configuration.

YAML files commonly use `.yaml` or `.yml` extensions.

```yaml
app: payment-service
environment: development
replicas: 2
```

## 2. Key-value pairs and indentation

A YAML key-value pair uses a colon between the key and its value. Indentation shows which values belong inside other values.

```yaml
# Store the application name at the top level.
app: payment-service

# Create a group of database settings.
database:
  # This host value belongs inside database.
  host: db.example.local

  # This port value also belongs inside database.
  port: 5432
```

Use spaces for indentation. Do not use tab characters to indent YAML.

## 3. YAML lists

Each list item begins with a hyphen followed by a space.

```yaml
# Create a list of server names.
servers:
  # First item in the servers list.
  - web-server-01

  # Second item in the servers list.
  - web-server-02

  # Third item in the servers list.
  - database-server-01
```

YAML can combine key-value pairs, nested objects and lists:

```yaml
# Store the application name.
app: payment-service

# Store the deployment environment.
environment: production

# Store database settings as a nested group.
database:
  # Database server address.
  host: db.example.local

  # Database server port.
  port: 5432

# Store replica counts as a list.
replicas:
  # First replica count.
  - 2

  # Second replica count.
  - 3
```

## 4. Install PyYAML

Python does not include YAML support in its standard library. We use a package called **PyYAML**.

Run this command in your terminal:

```bash
python -m pip install pyyaml
```

This runs pip through the Python interpreter and installs PyYAML into that Python environment. You only need to install it once in the environment where you run your script.

Check whether it is installed:

```bash
python -m pip show pyyaml
```

## 5. Read YAML using yaml.safe_load()

Suppose `config.yaml` contains:

```yaml
app: payment-service
environment: development
replicas: 2
```

Read it with Python:

```python
# Import PyYAML. The package is imported using the name yaml.
import yaml

# Open config.yaml in read mode using UTF-8 text encoding.
with open("config.yaml", "r", encoding="utf-8") as file:
    # Read the YAML file and convert it into Python objects safely.
    config = yaml.safe_load(file)

# Print the complete configuration.
print(config)

# Read and print the application name.
print("Application:", config["app"])

# Read and print the environment.
print("Environment:", config["environment"])
```

For this file, `safe_load()` returns a Python dictionary.

## 6. Why use safe_load()?

For normal configuration files, prefer `yaml.safe_load(file)`. It loads standard YAML data types without constructing arbitrary Python objects from the input. This matters when reading YAML that may come from an untrusted source.

Do not use unsafe YAML loading for files you do not trust.

## 7. Write YAML using yaml.safe_dump()

```python
# Import PyYAML.
import yaml

# Create a dictionary containing application settings.
config = {
    "app": "payment-service",  # Store the application name.
    "environment": "development",  # Store the environment.
    "replicas": 2  # Store the number of instances.
}

# Open config.yaml in write mode. Existing content will be replaced.
with open("config.yaml", "w", encoding="utf-8") as file:
    # Convert the dictionary into YAML and write it to the file.
    # sort_keys=False keeps keys in the order added to the dictionary.
    yaml.safe_dump(config, file, sort_keys=False)

# Confirm that the file was written.
print("YAML configuration saved.")
```

The file will contain:

```yaml
app: payment-service
environment: development
replicas: 2
```

## 8. Read nested YAML values

Suppose `config.yaml` contains:

```yaml
app: payment-service
database:
  host: db.example.local
  port: 5432
servers:
  - web-server-01
  - web-server-02
```

```python
# Import PyYAML.
import yaml

# Open the YAML configuration file in read mode.
with open("config.yaml", "r", encoding="utf-8") as file:
    # Convert the YAML content into Python objects.
    config = yaml.safe_load(file)

# Access the nested database object and read its host.
print("Database host:", config["database"]["host"])

# Access the nested database object and read its port.
print("Database port:", config["database"]["port"])

# Read the first server from the servers list.
print("First server:", config["servers"][0])
```

## 9. JSON and YAML comparison

| Feature | JSON | YAML |
|---|---|---|
| Common extensions | `.json` | `.yaml`, `.yml` |
| Structure | Braces, brackets and commas | Indentation and colons |
| Lists | Square brackets | Hyphen-prefixed items |
| Comments | Not supported | Supported with `#` |
| Python support | Built-in `json` module | PyYAML package |

### Common YAML mistakes

- Incorrect indentation.
- Using tabs instead of spaces.
- Putting a nested value at the wrong indentation level.
- Forgetting the space after a list hyphen.
- Assuming PyYAML is installed when it is not.
- Using unsafe loading for untrusted YAML.

### Check your understanding

1. What is YAML commonly used for in DevOps?
2. Why is indentation important?
3. How do you write a list in YAML?
4. Which package lets Python work with YAML?
5. What is the difference between `yaml.safe_load()` and `yaml.safe_dump()`?
6. Why is `safe_load()` preferred for untrusted YAML?

---
