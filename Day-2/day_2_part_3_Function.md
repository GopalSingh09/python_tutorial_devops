# Part 3: Functions – Reusable Blocks of Code

## 1. What Is a Function?

A function is a reusable block of code that performs a particular task.

Imagine that a DevOps script needs to display a server status several times. Instead of writing the same code repeatedly, you can put that code inside a function and call it whenever needed.

Functions help you:

- Avoid repeating code.
- Break a large program into smaller tasks.
- Make code easier to read and maintain.
- Reuse the same logic with different values.
- Test individual parts of a program more easily.

## 2. Defining a Function with `def`

Python uses the `def` keyword to define a function.

Syntax:

```python
def function_name():
    # Code inside the function
```

Example:

```python
def greet():
    print("Welcome to Python for DevOps!")

greet()
```

Output:

```text
Welcome to Python for DevOps!
```

Explanation:

- `def` tells Python that a function is being defined.
- `greet` is the function name.
- Parentheses `()` follow the function name.
- The colon `:` starts the function body.
- The indented line belongs to the function.
- `greet()` calls the function and runs its code.

Defining a function does not run it automatically. You must call it.

## 3. Calling a Function More Than Once

Once a function is defined, you can call it whenever you need it.

```python
def show_status():
    print("Checking server status...")

show_status()
show_status()
show_status()
```

Output:

```text
Checking server status...
Checking server status...
Checking server status...
```

The same function is reused three times.

## 4. Parameters and Arguments

Parameters allow a function to receive information. This makes the function reusable with different values.

Example:

```python
def greet_user(name):
    print("Hello,", name)

greet_user("Alex")
greet_user("Sam")
```

Output:

```text
Hello, Alex
Hello, Sam
```

Here:

- `name` is a **parameter**. It is the variable listed in the function definition.
- `"Alex"` and `"Sam"` are **arguments**. They are the actual values passed when calling the function.

### 4.1 Multiple parameters

A function can accept more than one parameter.

```python
def show_server_status(server_name, status):
    print(server_name, ":", status)

show_server_status("web-01", "running")
show_server_status("db-01", "stopped")
```

Output:

```text
web-01 : running
db-01 : stopped
```

The arguments are passed in the same order as the parameters.

### 4.2 Positional arguments

With positional arguments, Python matches values to parameters based on their position.

```python
def create_server_report(server_name, environment):
    print("Server:", server_name)
    print("Environment:", environment)

create_server_report("web-01", "production")
```

The first argument goes to `server_name`, and the second goes to `environment`.

### 4.3 Keyword arguments

You can also specify parameter names when calling a function.

```python
def create_server_report(server_name, environment):
    print("Server:", server_name)
    print("Environment:", environment)

create_server_report(environment="production", server_name="web-01")
```

Output:

```text
Server: web-01
Environment: production
```

Keyword arguments make function calls easier to read. Their order does not need to match the parameter order when the names are provided.

## 5. Return Values with `return`

A function can send a result back to the part of the program that called it. This is done using `return`.

```python
def add_numbers(a, b):
    result = a + b
    return result

total = add_numbers(10, 5)

print(total)
```

Output:

```text
15
```

How it works:

1. The function receives `10` and `5`.
2. It adds the values.
3. `return` sends the result back.
4. The result is stored in `total`.
5. `print()` displays it.

A returned value can be stored, compared, passed to another function, or used in further calculations.

## 6. Difference Between `print()` and `return`

These two have different purposes.

- `print()` displays information on the screen.
- `return` sends a value back to the caller.

Example using `print()`:

```python
def get_server_status():
    print("running")

status = get_server_status()

print("Stored value:", status)
```

Output:

```text
running
Stored value: None
```

The function displayed `"running"`, but it did not return that text. A function without an explicit `return` statement returns `None`.

Example using `return`:

```python
def get_server_status():
    return "running"

status = get_server_status()

print("Stored value:", status)
```

Output:

```text
Stored value: running
```

Use `print()` when you want to display a message. Use `return` when you want the function to provide a result that the rest of the program can use.

## 7. Default Parameters

A default parameter has a value that Python uses when the caller does not provide an argument for it.

```python
def greet_user(name="Guest"):
    print("Hello,", name)

greet_user()
greet_user("Alex")
```

Output:

```text
Hello, Guest
Hello, Alex
```

In the first call, no argument is provided, so Python uses `"Guest"`.

In the second call, `"Alex"` replaces the default value.

### Practical example

```python
def show_environment(environment="development"):
    print("Current environment:", environment)

show_environment()
show_environment("production")
```

Output:

```text
Current environment: development
Current environment: production
```

Default parameters are useful when a function has a common value that does not need to be supplied every time.

## 8. Variable Scope: Local and Global Variables

Scope describes where a variable can be accessed in a program.

### 8.1 Local variables

A local variable is created inside a function. It is normally available only inside that function.

```python
def check_server():
    server_name = "web-01"
    print(server_name)

check_server()
```

Output:

```text
web-01
```

Trying to use `server_name` outside the function will cause a `NameError` because that local variable is not available there.

### 8.2 Global variables

A global variable is created outside functions. It can be read from functions in the same module.

```python
environment = "production"

def show_environment():
    print(environment)

show_environment()
```

Output:

```text
production
```

The function can read the global variable.

### 8.3 Changing a global variable

If you need to assign a new value to a global variable from inside a function, Python provides the `global` keyword.

```python
status = "starting"

def update_status():
    global status
    status = "running"

update_status()

print(status)
```

Output:

```text
running
```

Use global variables carefully. Too many global variables can make a program harder to understand because different parts of the program can change the same value.

For most beginner scripts, passing values through function parameters and returning results is usually easier to manage.

## 9. A DevOps Example: Reusable Disk Usage Check

A function can contain the logic for checking disk usage. We can then reuse it for different servers.

```python
def check_disk_usage(usage):
    if usage >= 90:
        return "CRITICAL"
    elif usage >= 75:
        return "WARNING"
    else:
        return "OK"

print(check_disk_usage(65))
print(check_disk_usage(82))
print(check_disk_usage(95))
```

Output:

```text
OK
WARNING
CRITICAL
```

The function receives a usage value and returns a status. The same logic works for any suitable numeric value.

## 10. Common Mistakes

### Mistake 1: Defining a function but never calling it

The function body does not run until the function is called.

### Mistake 2: Forgetting the parentheses when calling

Use `show_status()`, not `show_status`, when you want to call the function.

### Mistake 3: Passing the wrong number of arguments

If a function requires two parameters, calling it with only one argument may raise a `TypeError`, unless the other parameter has a default value.

### Mistake 4: Expecting `print()` to return a value

`print()` displays output. It does not return that displayed text.

### Mistake 5: Using a local variable outside its function

A variable created inside a function is not automatically available outside it.

## 11. Practice Exercises

### Exercise 1: Greeting function

Create a function called `greet()` that prints a welcome message. Call it twice.

### Exercise 2: Function with a parameter

Create a function called `show_server()` that accepts a server name and prints it.

Call it with at least three different server names.

### Exercise 3: Addition function

Create a function that accepts two numbers and returns their sum. Store the returned value in a variable and print it.

### Exercise 4: Default parameter

Create a function called `show_environment()` with a default environment of `"development"`.

Call it once without an argument and once with `"production"`.

### Exercise 5: Disk usage function

Create a function that accepts a disk usage percentage and returns:

- `"CRITICAL"` for usage of `90` or above.
- `"WARNING"` for usage of `75` or above.
- `"OK"` otherwise.

Test it with `60`, `80`, and `95`.

### Exercise 6: Local and global variables

Create a global variable called `environment`. Create a function that prints it. Then create a local variable with a different name inside another function.

Observe where each variable can be accessed.

## 12. Quick Recap

- `def` defines a function.
- Calling a function runs its code.
- Parameters are variables listed in the function definition.
- Arguments are values passed when calling a function.
- `return` sends a result back to the caller.
- `print()` displays output but does not return that output.
- Default parameters provide values when an argument is not supplied.
- Local variables belong to their function.
- Global variables are defined outside functions.

**Key takeaway:** Functions organise code into reusable tasks. They make automation scripts easier to read, update, test, and reuse.
