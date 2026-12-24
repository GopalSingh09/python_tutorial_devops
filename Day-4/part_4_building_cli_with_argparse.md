# Part 4: Building a CLI with argparse

## 1. What is argparse?

`argparse` is a Python module for creating command-line interfaces. It helps you:
- Define argument names.
- Read argument values.
- Make arguments required or optional.
- Display help information.
- Show useful errors when arguments are missing or invalid.

You do not need to install it. It comes with Python.

## 2. Your first argparse script

Create `greet.py`:

```python
import argparse

parser = argparse.ArgumentParser(
    description="A simple greeting program"
)

parser.add_argument("--name")

args = parser.parse_args()

print(f"Hello, {args.name}")
```

Run:

```bash
python greet.py --name Alex
```

Output:

```text
Hello, Alex
```

Understand the main lines:

- `ArgumentParser(...)` creates the parser.
- `add_argument("--name")` tells it to accept `--name`.
- `parse_args()` reads the values provided in the terminal.
- `args.name` contains the value passed by the user.

## 3. Add a required argument

Use `required=True` when the script cannot work without a value.

```python
import argparse

parser = argparse.ArgumentParser(
    description="Check a deployment target"
)

parser.add_argument("--environment", required=True)

args = parser.parse_args()

print(f"Deployment target: {args.environment}")
```

Run:

```bash
python deploy.py --environment staging
```

Output:

```text
Deployment target: staging
```

If you omit `--environment`, `argparse` displays an error and usage instructions.

## 4. Add an optional argument with a default

```python
import argparse

parser = argparse.ArgumentParser(
    description="Show application settings"
)

parser.add_argument("--environment", required=True)
parser.add_argument("--name", default="My Application")

args = parser.parse_args()

print("Application:", args.name)
print("Environment:", args.environment)
```

Run without `--name`:

```bash
python app_info.py --environment testing
```

Output:

```text
Application: My Application
Environment: testing
```

Run with a different name:

```bash
python app_info.py --environment production --name PaymentService
```

Output:

```text
Application: PaymentService
Environment: production
```

The default is used when the optional argument is not provided.

## 5. Add help information

`argparse` automatically creates `--help`.

Run:

```bash
python app_info.py --help
```

Example output:

```text
usage: app_info.py [-h] --environment ENVIRONMENT [--name NAME]

Show application settings

options:
  -h, --help
  --environment ENVIRONMENT
  --name NAME
```

The exact formatting can vary slightly by Python version.

Help information makes a CLI tool easier for other people to use.

## 6. Restrict allowed values with choices

A deployment script might support only `development`, `staging` and `production`.

```python
import argparse

parser = argparse.ArgumentParser(
    description="Select a deployment environment"
)

parser.add_argument(
    "--environment",
    required=True,
    choices=["development", "staging", "production"]
)

args = parser.parse_args()

print("Selected environment:", args.environment)
```

Valid command:

```bash
python deploy.py --environment staging
```

Invalid command:

```bash
python deploy.py --environment testing
```

`argparse` reports that `testing` is not an allowed choice.

## 7. Add a flag

A **flag** turns an option on or off.

```python
import argparse

parser = argparse.ArgumentParser(
    description="Application status tool"
)

parser.add_argument(
    "--verbose",
    action="store_true",
    help="Show detailed information"
)

args = parser.parse_args()

if args.verbose:
    print("Detailed information is enabled.")
else:
    print("Normal output.")
```

Run normally:

```bash
python status.py
```

Run with the flag:

```bash
python status.py --verbose
```

When `--verbose` is provided, `args.verbose` becomes `True`. Otherwise, it is `False`.

### Check your understanding

1. What is `argparse` used for?
2. What does `required=True` do?
3. What does `default` do?
4. How do you display help information?
5. What does `choices` do?
6. What is a flag such as `--verbose` used for?

---