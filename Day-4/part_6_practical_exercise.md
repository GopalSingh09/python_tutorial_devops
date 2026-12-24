# Part 6: Practical Exercise: Build a Deployment Check CLI

In this exercise, you will build a small command-line tool. It accepts an environment name and checks whether a configuration file exists.

## Task

Create `deployment_check.py`.

Your script should:

1. Accept a required `--environment` argument.
2. Allow only `development`, `staging` or `production`.
3. Accept an optional `--config` argument.
4. Use `settings.json` as the default configuration file.
5. Check whether the configuration file exists and is a file.
6. Print a clear success or failure message.
7. Return exit code `0` if the file exists.
8. Return a non-zero exit code if it is missing.

## Example solution

```python
import argparse
import sys
from pathlib import Path

parser = argparse.ArgumentParser(
    description="Check whether a deployment configuration file exists."
)

parser.add_argument(
    "--environment",
    required=True,
    choices=["development", "staging", "production"],
    help="Deployment environment"
)

parser.add_argument(
    "--config",
    default="settings.json",
    help="Path to the configuration file"
)

args = parser.parse_args()

config_file = Path(args.config)

print("Deployment environment:", args.environment)
print("Configuration file:", config_file)

if not config_file.is_file():
    print("Error: Configuration file was not found.")
    sys.exit(1)

print("Configuration file found.")
print("Deployment check completed successfully.")

sys.exit(0)
```

## Try the script

Use the default configuration path:

```bash
python deployment_check.py --environment staging
```

The script looks for `settings.json` in the current working directory.

Provide a different configuration file:

```bash
python deployment_check.py --environment production --config production.json
```

Try an invalid environment:

```bash
python deployment_check.py --environment testing
```

`argparse` reports that `testing` is not an allowed choice.

Display help:

```bash
python deployment_check.py --help
```

## Understand the important parts

**Required environment**

```python
parser.add_argument(
    "--environment",
    required=True,
    choices=["development", "staging", "production"]
)
```

The user must provide an environment, and it must match one of the allowed choices.

**Optional configuration path**

```python
parser.add_argument(
    "--config",
    default="settings.json"
)
```

The user can provide a different file. If they do not, the script uses `settings.json`.

**Check the file**

```python
if not config_file.is_file():
    print("Error: Configuration file was not found.")
    sys.exit(1)
```

If the file is missing, the program reports failure using a non-zero exit code.

**Report success**

```python
sys.exit(0)
```

The program returns a success exit code when the file is found.

---
