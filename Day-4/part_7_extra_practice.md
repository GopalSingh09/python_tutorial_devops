# Part 7: Extra Practice

Try these tasks without copying the example solution.

## Exercise 1: Python version checker

Write a script that:
1. Runs `python --version` using `subprocess.run()`.
2. Captures the output.
3. Prints the output.
4. Prints the command's exit code.

Hint: Use `capture_output=True` and `text=True`.

## Exercise 2: Greeting CLI

Create `greet.py` using `argparse`.

It should:
1. Accept `--name`.
2. Use `Guest` as the default name.
3. Print a greeting.

Try running it with and without `--name`.

## Exercise 3: Environment selector

Create a script that:
1. Requires `--environment`.
2. Allows `development`, `staging` or `production`.
3. Prints the selected environment.

Hint: Use `choices`.

## Exercise 4: Verbose flag

Create a script that accepts `--verbose`.

- Without the flag, print `Normal mode`.
- With the flag, print `Verbose mode enabled`.

Hint: Use `action="store_true"`.

## Exercise 5: File checker with exit codes

Create a script that:
1. Accepts a required `--file` argument.
2. Checks whether the file exists.
3. Returns `0` if the file exists.
4. Returns `1` if it does not exist.

Hint: Use `argparse`, `pathlib` and `sys.exit()`.

## Exercise 6: Safe command runner

Write a script that:
1. Runs `python --version`.
2. Captures standard output and standard error.
3. Uses a timeout of 10 seconds.
4. Prints the exit code.
5. Handles a missing executable and a timeout.

Hint: Use `FileNotFoundError` and `subprocess.TimeoutExpired`.

---

# Module 4 Recap

In this module, you learned:

- A CLI tool is controlled through commands typed into a terminal.
- Command-line arguments provide information to a script when it starts.
- Exit code `0` normally means success; a non-zero code indicates failure or another condition.
- The `subprocess` module lets Python start other programs.
- `subprocess.run()` runs a command and waits for it to finish.
- Passing arguments as a list is generally safer and more predictable.
- `capture_output=True` captures standard output and standard error.
- `text=True` makes captured output available as strings.
- `check=True` raises an exception when a command returns a non-zero exit code.
- `timeout` limits how long Python waits for a command.
- `sys.argv` provides basic access to command-line arguments.
- `argparse` creates command-line tools with required and optional arguments.
- `--help` displays usage information.
- `sys.exit()` can return an exit code from a script.
- Operating-system commands can differ between Windows and Linux.
- Python libraries such as `pathlib` are often preferable for basic file operations.

## Final readiness checklist

You are ready to move to the next module when you can do the following without copying the examples:

- [ ] Explain what a CLI tool is.
- [ ] Explain what command-line arguments are.
- [ ] Explain why exit codes matter.
- [ ] Run a command using `subprocess.run()`.
- [ ] Capture and print command output.
- [ ] Read a command's return code.
- [ ] Explain the difference between `stdout` and `stderr`.
- [ ] Use `text=True`, `check=True` and `timeout`.
- [ ] Handle a command that cannot be found.
- [ ] Handle a command that takes too long.
- [ ] Explain why passing command arguments as a list is preferred.
- [ ] Read basic arguments using `sys.argv`.
- [ ] Create a CLI using `argparse`.
- [ ] Add required and optional arguments.
- [ ] Use `--help`, `choices` and a boolean flag.
- [ ] Return a non-zero exit code when a required file is missing.
- [ ] Explain why Windows and Linux commands may differ.

**Next module:** JSON, YAML and Regular Expressions.
