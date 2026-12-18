# Part 1: Conditions – `if`, `elif`, `else`, and Logical Operators

## 1. What Are Conditions?

A condition allows a Python program to make a decision.

For example, a monitoring script may need to decide:

- Is disk usage too high?
- Is a service running?
- Is a server healthy?
- Should a warning be displayed?

Python checks a condition and runs the relevant block of code depending on whether the condition is `True` or `False`.

## 2. The `if` Statement

The `if` statement runs a block of code only when its condition is `True`.

Syntax:

```python
if condition:
    # Code runs when the condition is True
```

Example:

```python
disk_usage = 85

if disk_usage > 80:
    print("Warning: Disk usage is high!")
```

Output:

```text
Warning: Disk usage is high!
```

The condition `disk_usage > 80` is `True`, so Python executes the indented `print()` statement.

If the disk usage were `60`, the condition would be `False`, and the message would not be printed.

### Important: Indentation

Python uses indentation (spaces at the beginning of a line) to identify which statements belong to a condition.

```python
if disk_usage > 80:
    print("Warning: Disk usage is high!")
    print("Please check the server.")
```

Both indented statements belong to the `if` block.

Use consistent indentation. Four spaces are the standard convention in Python.

## 3. The `else` Statement

Use `else` when you want to run another block if the `if` condition is `False`.

```python
disk_usage = 60

if disk_usage > 80:
    print("Warning: Disk usage is high!")
else:
    print("Disk usage is normal.")
```

Output:

```text
Disk usage is normal.
```

Python runs either the `if` block or the `else` block.

## 4. The `elif` Statement

`elif` means "else if". It allows you to check more than one condition.

```python
disk_usage = 85

if disk_usage >= 90:
    print("CRITICAL: Disk usage is very high.")
elif disk_usage >= 75:
    print("WARNING: Disk usage is high.")
else:
    print("OK: Disk usage is normal.")
```

Output:

```text
WARNING: Disk usage is high.
```

Python checks conditions from top to bottom:

1. If the first condition is `True`, its block runs and the remaining conditions are skipped.
2. Otherwise, Python checks the next `elif` condition.
3. If none of the conditions are `True`, the `else` block runs.

You can use more than one `elif` when needed. An `else` block is optional.

## 5. Comparison Operators

Comparison operators compare two values. They always produce a Boolean result: `True` or `False`.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | Equal to | `10 == 10` | `True` |
| `!=` | Not equal to | `10 != 5` | `True` |
| `>` | Greater than | `10 > 5` | `True` |
| `<` | Less than | `5 < 10` | `True` |
| `>=` | Greater than or equal to | `10 >= 10` | `True` |
| `<=` | Less than or equal to | `5 <= 10` | `True` |

Example:

```python
service_status = "running"

if service_status == "running":
    print("Service is available.")
```

Output:

```text
Service is available.
```

Remember:

- `=` assigns a value to a variable.
- `==` compares two values.

## 6. Logical Operators: `and`, `or`, and `not`

Logical operators combine or reverse conditions. They are useful when a decision depends on more than one check.

### 6.1 `and`

`and` returns `True` only when both conditions are `True`.

```python
cpu_usage = 65
disk_usage = 70

if cpu_usage < 80 and disk_usage < 80:
    print("Server usage is within limits.")
```

Output:

```text
Server usage is within limits.
```

Both conditions are true, so the message is printed.

If either condition is false, the combined condition is false.

### 6.2 `or`

`or` returns `True` when at least one condition is `True`.

```python
cpu_usage = 90
disk_usage = 60

if cpu_usage > 80 or disk_usage > 80:
    print("Warning: A resource limit has been crossed.")
```

Output:

```text
Warning: A resource limit has been crossed.
```

CPU usage is above 80, so the combined condition is true.

### 6.3 `not`

`not` reverses a Boolean result:

- `not True` becomes `False`.
- `not False` becomes `True`.

```python
service_running = False

if not service_running:
    print("Service is not running.")
```

Output:

```text
Service is not running.
```

### 6.4 Quick logical operator comparison

| Operator | Result is `True` when... |
|---|---|
| `and` | Both conditions are true |
| `or` | At least one condition is true |
| `not` | The condition is false |

## 7. A Simple DevOps Example: Server Health Check

A script can check CPU and disk usage and display a health message.

```python
cpu_usage = 65
disk_usage = 85

if cpu_usage >= 90 or disk_usage >= 90:
    print("CRITICAL: Server needs immediate attention.")
elif cpu_usage >= 75 or disk_usage >= 75:
    print("WARNING: Server usage is high.")
else:
    print("OK: Server is healthy.")
```

Output:

```text
WARNING: Server usage is high.
```

This is a simplified example using values stored in variables. Real monitoring scripts would collect the values from the operating system or a monitoring service.

## 8. Common Mistakes

### Mistake 1: Forgetting the colon

Incorrect:

```python
if disk_usage > 80
    print("High usage")
```

Correct:

```python
if disk_usage > 80:
    print("High usage")
```

### Mistake 2: Incorrect indentation

The statements inside an `if`, `elif`, or `else` block must be indented.

### Mistake 3: Using `=` instead of `==`

Incorrect:

```python
if service_status = "running":
    print("Service is running")
```

Correct:

```python
if service_status == "running":
    print("Service is running")
```

### Mistake 4: Mixing up `and` and `or`

- Use `and` when every condition must be true.
- Use `or` when at least one condition must be true.

## 9. Practice Exercises

### Exercise 1: Positive, negative, or zero

Ask the user to enter a number. Print whether the number is positive, negative, or zero.

### Exercise 2: Service status

Create a variable called `service_status`.

- If it is `"running"`, print `"Service is available."`
- Otherwise, print `"Service is unavailable."`

### Exercise 3: Disk usage levels

Create a variable called `disk_usage`.

- At `90` or above, print `CRITICAL`.
- At `75` or above, print `WARNING`.
- Otherwise, print `OK`.

### Exercise 4: Multiple conditions

Create variables for CPU and memory usage.

Print `"Server is healthy"` only when both CPU usage and memory usage are below `80`.

### Exercise 5: Service alert

Create two Boolean variables:

```python
web_service_running = True
database_service_running = False
```

Print a warning if either service is not running. Use `or` and `not`.

### Exercise 6: Deployment check

A deployment is allowed only when:

- The environment is `"production"`.
- Tests have passed.
- Approval has been received.

Use conditions and logical operators to print whether deployment is allowed.

## 10. Quick Recap

- `if` runs code when a condition is true.
- `elif` checks another condition when earlier conditions are false.
- `else` runs when none of the preceding conditions are true.
- Comparison operators compare values.
- `and` requires both conditions to be true.
- `or` requires at least one condition to be true.
- `not` reverses a Boolean result.
- Indentation defines the blocks of code.

**Key takeaway:** Conditions allow a script to make decisions automatically instead of following the same instructions every time.
