# Part 2: Loops – `for`, `while`, `range()`, `break`, and `continue`

## 1. What Are Loops?

A loop repeats a block of code.

Imagine that you have 20 server names and want to print each name. You could write 20 separate `print()` statements, but that would take unnecessary time.

A loop allows you to write the instruction once and repeat it for each server.

Loops are useful in DevOps for:

- Checking multiple servers.
- Checking service statuses.
- Processing log files.
- Working through lists of cloud resources.
- Repeating a task a fixed number of times.

Python has two main types of loops:

1. `for` loop
2. `while` loop

## 2. The `for` Loop

A `for` loop goes through items in a collection, one item at a time.

Syntax:

```python
for item in collection:
    # Code to run for each item
```

Example:

```python
servers = ["web-01", "web-02", "db-01"]

for server in servers:
    print(server)
```

Output:

```text
web-01
web-02
db-01
```

How it works:

1. Python takes the first item from the list.
2. It stores that item in the variable `server`.
3. It runs the indented code.
4. It moves to the next item.
5. It stops when there are no more items.

The variable name `server` is not special. You can choose another meaningful name.

## 3. Using a `for` Loop with a Dictionary

A dictionary stores information as key-value pairs. You can loop through its items using `.items()`.

```python
services = {
    "nginx": "running",
    "mysql": "stopped",
    "redis": "running"
}

for service, status in services.items():
    print(service, status)
```

Output:

```text
nginx running
mysql stopped
redis running
```

Here:

- `service` receives the key.
- `status` receives the value.
- `.items()` provides each key-value pair.

## 4. The `range()` Function

`range()` generates a sequence of numbers. It is commonly used when you want to repeat something a specific number of times.

Example:

```python
for number in range(5):
    print(number)
```

Output:

```text
0
1
2
3
4
```

`range(5)` starts at `0` and stops before `5`.

### 4.1 `range(start, stop)`

You can provide a starting and ending value.

```python
for number in range(1, 6):
    print(number)
```

Output:

```text
1
2
3
4
5
```

The stop value is not included.

### 4.2 `range(start, stop, step)`

The third value controls how much the number increases or decreases each time.

```python
for number in range(2, 11, 2):
    print(number)
```

Output:

```text
2
4
6
8
10
```

## 5. The `while` Loop

A `while` loop repeats a block of code as long as its condition remains `True`.

Syntax:

```python
while condition:
    # Code to repeat
```

Example:

```python
attempt = 1

while attempt <= 3:
    print("Checking service. Attempt:", attempt)
    attempt += 1
```

Output:

```text
Checking service. Attempt: 1
Checking service. Attempt: 2
Checking service. Attempt: 3
```

How it works:

1. Python checks whether `attempt <= 3`.
2. If the condition is true, the loop body runs.
3. `attempt += 1` increases the value by one.
4. Python checks the condition again.
5. When the condition becomes false, the loop stops.

### Important: Update the condition

A `while` loop needs a way to eventually stop, unless it is intentionally designed to run continuously.

If the condition never becomes false, the loop may run forever. This is called an infinite loop.

Incorrect example:

```python
attempt = 1

while attempt <= 3:
    print(attempt)
```

The value of `attempt` never changes, so the condition stays true.

Correct version:

```python
attempt = 1

while attempt <= 3:
    print(attempt)
    attempt += 1
```

## 6. `break`: Stop a Loop

The `break` statement immediately exits the current loop.

Example:

```python
servers = ["web-01", "web-02", "db-01", "cache-01"]

for server in servers:
    if server == "db-01":
        print("Database server found.")
        break

    print("Checking:", server)
```

Output:

```text
Checking: web-01
Checking: web-02
Database server found.
```

When Python reaches `break`, it stops the loop. It does not process the remaining items.

## 7. `continue`: Skip the Current Loop Item

The `continue` statement skips the remaining code in the current iteration and moves to the next item.

Example:

```python
servers = ["web-01", "maintenance", "db-01"]

for server in servers:
    if server == "maintenance":
        continue

    print("Checking:", server)
```

Output:

```text
Checking: web-01
Checking: db-01
```

The item `"maintenance"` is skipped.

### Difference between `break` and `continue`

| Statement | What it does |
|---|---|
| `break` | Stops the loop completely |
| `continue` | Skips the current iteration and moves to the next one |

## 8. Avoiding Endless Loops

An infinite loop happens when a loop's condition never becomes false, or when the loop is intentionally written to continue forever.

Example:

```python
while True:
    print("Monitoring service...")
```

This loop keeps running until it is stopped from outside or reaches a `break` statement.

### How to stop a running Python program

If a Python script is running in a terminal and you need to stop it:

- Press `Ctrl + C` in the terminal.
- In VS Code, you can also use the terminal's stop or kill control.

Python usually responds to `Ctrl + C` by raising a `KeyboardInterrupt`.

Do not use an endless loop accidentally. Make sure a `while` loop has a clear stopping condition or a planned way to exit.

## 9. DevOps Example: Check Multiple Service Statuses

Suppose we have a few services and want to check whether each one is running.

```python
services = {
    "nginx": "running",
    "mysql": "stopped",
    "redis": "running",
    "docker": "stopped"
}

for service, status in services.items():
    if status == "running":
        print(service, "is healthy.")
    else:
        print(service, "needs attention.")
```

Output:

```text
nginx is healthy.
mysql needs attention.
redis is healthy.
docker needs attention.
```

This is a simple example using stored values. In a real DevOps script, Python could collect service statuses from the operating system or another monitoring tool.

## 10. Common Mistakes

- Forgetting the colon after `for` or `while`.
- Forgetting indentation inside a loop.
- Forgetting to update the variable in a `while` loop.
- Expecting `range(5)` to include `5`. It stops before `5`.
- Using `break` when you only wanted to skip one item.
- Accidentally creating an infinite loop.

## 11. Practice Exercises

### Exercise 1: Print server names

Create a list of five server names. Use a `for` loop to print each name.

### Exercise 2: Repeat a message

Use `range()` to print `"Deployment started"` five times.

### Exercise 3: Count with a while loop

Use a `while` loop to print numbers from `1` to `5`.

### Exercise 4: Skip a server

Create a list of server names. Use `continue` to skip `"maintenance-server"` and print the remaining names.

### Exercise 5: Stop when found

Create a list of server names. Use `break` to stop the loop when `"db-01"` is found.

### Exercise 6: Check service statuses

Create a dictionary of at least four services and their statuses. Loop through the dictionary and print whether each service is running or needs attention.

### Exercise 7: Retry counter

Use a `while` loop to simulate three connection attempts. Print the attempt number each time.

## 12. Quick Recap

- A `for` loop goes through items in a collection.
- A `while` loop repeats while a condition is true.
- `range()` generates a sequence of numbers.
- `break` exits a loop.
- `continue` skips the current iteration.
- A `while` loop must have a sensible stopping condition.
- Press `Ctrl + C` to interrupt a running script in the terminal.

**Key takeaway:** Loops allow one piece of code to process many items or repeat a task without writing the same instructions again.