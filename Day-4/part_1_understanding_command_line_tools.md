# Module 4: Running Commands and Building CLI Scripts

## Learning goal

Learn how Python runs operating-system commands and how to create scripts that accept instructions from a terminal. By the end, you should be able to run a command, read its output and exit code, handle failures and timeouts, accept command-line arguments, and build a small CLI tool.

---

# Part 1: Understanding Command-Line Tools

## 1. What is a CLI tool?

A **command-line tool (CLI)** is a program controlled by typing commands into a terminal. CLI means **Command-Line Interface**.

Examples:

```bash
python --version
git status
python app.py
mkdir reports
```

A **terminal** is an application where you type commands and see their output. Examples include Windows PowerShell, Windows Command Prompt, Linux Terminal and macOS Terminal.

## 2. Why are CLI tools useful in DevOps?

A CLI tool can automate repeated tasks, such as:
- Checking whether a configuration file exists.
- Checking a folder for log files.
- Reporting service status.
- Validating a deployment environment.
- Running a backup task.
- Generating a CI/CD report.

## 3. What are command-line arguments?

A **command-line argument** is information passed to a program when it starts.

```bash
python greet.py --name Alex
```

Here, `greet.py` is the script, `--name` identifies an argument, and `Alex` is its value.

Another example:

```bash
python deploy.py --environment staging
```

The script receives `staging` as the environment value.

## 4. What is an exit code?

An **exit code** is a number returned by a program when it finishes. It tells the operating system or another program whether the task succeeded.

| Exit code | Common meaning |
|---|---|
| `0` | Success |
| Non-zero | Failure or another condition |

For example, a script might return `0` when a required file is found and `1` when it is missing. CI/CD pipelines use exit codes to decide whether a step succeeded or failed.

### Check your understanding

1. What does CLI stand for?
2. What is a terminal?
3. What is a command-line argument?
4. What does exit code `0` normally mean?
5. Why are exit codes useful in automation?

---

