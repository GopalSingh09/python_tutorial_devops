# Day 1 – Part 5: Operators and Type Conversion

## 1. What Are Operators?

Operators are symbols or keywords that tell Python to perform an action on one or more values.

For example:

```python
result = 10 + 5
print(result)
```

Output:

```text
15
```

Here, `+` is an operator. It tells Python to add the two numbers.

Python has different groups of operators. This lesson covers arithmetic operators, comparison operators, and basic type conversion.

---

## 2. Arithmetic Operators

Arithmetic operators perform mathematical calculations.

| Operator | Meaning | Example | Result |
|---|---|---|---:|
| `+` | Addition | `10 + 5` | `15` |
| `-` | Subtraction | `10 - 5` | `5` |
| `*` | Multiplication | `10 * 5` | `50` |
| `/` | Division | `10 / 5` | `2.0` |
| `//` | Floor division | `11 // 2` | `5` |
| `%` | Remainder (modulo) | `11 % 2` | `1` |
| `**` | Exponentiation (power) | `2 ** 3` | `8` |

### 2.1 Addition, subtraction and multiplication

```python
total_servers = 10
failed_servers = 2

healthy_servers = total_servers - failed_servers
server_groups = healthy_servers * 3

print(healthy_servers)
print(server_groups)
```

Output:

```text
8
24
```

### 2.2 Division `/`

The `/` operator performs regular division. Its result is a floating-point number, even when the answer has no decimal part.

```python
result = 10 / 5
print(result)
print(type(result))
```

Output:

```text
2.0
<class 'float'>
```

### 2.3 Floor division `//`

Floor division returns the quotient rounded down to the nearest whole number.

```python
print(11 // 2)
print(10 // 2)
```

Output:

```text
5
5
```

For positive numbers, this is the whole-number part of the division.

### 2.4 Remainder `%`

The modulo operator returns what is left over after division.

```python
print(11 % 2)
print(10 % 2)
```

Output:

```text
1
0
```

The remainder can help check whether a number is even or odd:

```python
number = 7

print(number % 2)
```

Output:

```text
1
```

If a number divided by `2` has a remainder of `0`, it is even. Otherwise, it is odd.

### 2.5 Power `**`

The power operator raises a number to an exponent.

```python
print(2 ** 3)
print(5 ** 2)
```

Output:

```text
8
25
```

---

## 3. Comparison Operators

Comparison operators compare two values. The result is always a Boolean value: `True` or `False`.

| Operator | Meaning | Example |
|---|---|---|
| `==` | Equal to | `10 == 10` |
| `!=` | Not equal to | `10 != 5` |
| `>` | Greater than | `10 > 5` |
| `<` | Less than | `5 < 10` |
| `>=` | Greater than or equal to | `10 >= 10` |
| `<=` | Less than or equal to | `5 <= 10` |

Example:

```python
disk_usage = 85

print(disk_usage > 80)
print(disk_usage == 85)
print(disk_usage < 50)
```

Output:

```text
True
True
False
```

### 3.1 A practical example

A monitoring script may compare disk usage with a warning threshold.

```python
disk_usage = 85
warning_limit = 80

print(disk_usage >= warning_limit)
```

Output:

```text
True
```

The result is `True` because disk usage is greater than or equal to the warning limit.

Comparison results can be stored in variables:

```python
disk_usage = 65

needs_attention = disk_usage > 80

print(needs_attention)
```

Output:

```text
False
```

### 3.2 Important: `=` and `==` are different

These two symbols have different purposes.

- `=` assigns a value to a variable.
- `==` checks whether two values are equal.

Assignment:

```python
server_count = 5
```

Comparison:

```python
print(server_count == 5)
```

Output:

```text
True
```

Using `=` when you mean to compare values is a common beginner mistake.

---

## 4. Type Conversion

Type conversion means changing a value from one data type to another.

For example, a number may arrive as text, but a calculation requires a numeric value. We can convert the text into an integer or a float.

Python provides built-in functions for common conversions.

| Function | Converts a value to | Example |
|---|---|---|
| `int()` | Integer | `int("100")` gives `100` |
| `float()` | Float | `float("99.50")` gives `99.5` |
| `str()` | String | `str(100)` gives `"100"` |
| `bool()` | Boolean | `bool(1)` gives `True` |

### 4.1 Convert text to an integer

```python
server_count = "5"

server_count = int(server_count)

print(server_count + 2)
print(type(server_count))
```

Output:

```text
7
<class 'int'>
```

Before conversion, `server_count` contains the string `"5"`. After `int()`, it contains the integer `5`, so Python can use it in arithmetic.

### 4.2 Convert text to a float

Use `float()` when the value may contain a decimal part.

```python
cpu_usage = "72.5"

cpu_usage = float(cpu_usage)

print(cpu_usage + 5)
print(type(cpu_usage))
```

Output:

```text
77.5
<class 'float'>
```

### 4.3 Convert a number to text

Use `str()` when you need to combine a number with text.

```python
server_count = 5

message = "Servers available: " + str(server_count)

print(message)
```

Output:

```text
Servers available: 5
```

This is useful when building status messages or displaying values.

### 4.4 Convert a value to a Boolean

The `bool()` function converts a value to `True` or `False`.

```python
print(bool(1))
print(bool(0))
print(bool(""))
print(bool("Python"))
```

Output:

```text
True
False
False
True
```

Some common rules:

- `0` becomes `False`.
- An empty string `""` becomes `False`.
- A non-zero number becomes `True`.
- A non-empty string becomes `True`, including the string `"False"`.

**Important:** `bool("False")` is `True` because `"False"` is a non-empty string. Python does not interpret that text as the Boolean value `False`.

---

## 5. Why Type Conversion Matters with User Input

The `input()` function collects information from the user. It always returns the entered value as a string, even when the user types digits.

Consider this example:

```python
server_count = input("Enter the number of servers: ")

print(type(server_count))
```

If the user enters `5`, the output is:

```text
<class 'str'>
```

The value is text, not an integer.

To perform arithmetic, convert it:

```python
server_count = input("Enter the number of servers: ")

server_count = int(server_count)

print(server_count + 2)
```

If the user enters `5`, the output is:

```text
7
```

For decimal input, use `float()`:

```python
cpu_usage = float(input("Enter CPU usage: "))

print(cpu_usage + 5)
```

If the user enters `72.5`, the output is:

```text
77.5
```

---

## 6. Common Errors to Avoid

### Error 1: Adding a string to an integer

```python
server_count = "5"

print(server_count + 2)
```

This causes a `TypeError` because `"5"` is a string and `2` is an integer.

Correct version:

```python
server_count = "5"

print(int(server_count) + 2)
```

Output:

```text
7
```

### Error 2: Converting non-numeric text to an integer

```python
number = int("hello")
```

This causes a `ValueError` because `"hello"` does not represent a valid integer.

The same issue can happen if a user enters unexpected text when a program is expecting a number. We will learn how to handle such errors in the next module.

### Error 3: Using `=` instead of `==` for comparison

Remember:

```python
status_code = 200       # Assign a value
print(status_code == 200)  # Compare a value
```

Output:

```text
True
```

### Error 4: Forgetting that `input()` returns text

```python
count = input("Enter a count: ")
print(count + "2")
```

If the user enters `5`, this displays `52`, because Python joins two strings.

For numeric addition, convert the input:

```python
count = int(input("Enter a count: "))
print(count + 2)
```

If the user enters `5`, this displays `7`.

---

## 7. Practice Exercises

Try these exercises before checking the recap.

### Exercise 1: Server calculation

Create two variables:

- `total_servers = 12`
- `failed_servers = 3`

Calculate and print the number of healthy servers.

Expected output:

```text
9
```

### Exercise 2: Arithmetic operators

Use the values `17` and `5`. Print the results of:

- Addition
- Subtraction
- Multiplication
- Division
- Floor division
- Remainder

### Exercise 3: Disk usage comparison

Create a variable called `disk_usage` and assign it the value `90`.

Print whether disk usage is greater than `80`.

Expected output:

```text
True
```

### Exercise 4: Type conversion

Create a variable:

```python
server_count = "8"
```

Convert it into an integer and add `4`.

Expected output:

```text
12
```

### Exercise 5: User input

Ask the user to enter the number of running services. Convert the input to an integer and print how many services there would be after starting two more.

Example: if the user enters `6`, the output should be:

```text
8
```

### Exercise 6: Status message

Create an integer variable called `failed_jobs` with the value `3`.

Convert it to a string and print this message:

```text
Failed jobs: 3
```

---

## 8. Quick Recap

| Concept | What to remember |
|---|---|
| Arithmetic operators | Perform calculations such as addition, division and remainder |
| Comparison operators | Compare values and return `True` or `False` |
| `=` | Assigns a value to a variable |
| `==` | Checks whether two values are equal |
| `int()` | Converts a suitable value to an integer |
| `float()` | Converts a suitable value to a float |
| `str()` | Converts a value to text |
| `bool()` | Converts a value to `True` or `False` |
| `input()` | Always returns the entered value as a string |

## 9. Readiness Check

You are ready to move forward when you can:

- [ ] Use arithmetic operators to perform basic calculations.
- [ ] Explain the difference between `/`, `//` and `%`.
- [ ] Compare two values and understand a `True` or `False` result.
- [ ] Explain the difference between `=` and `==`.
- [ ] Convert strings to integers and floats when appropriate.
- [ ] Convert numbers to strings to include them in messages.
- [ ] Explain why values received through `input()` may need conversion.

**Key takeaway:** Operators let Python calculate and compare values. Type conversion helps ensure that values are in the correct data type before you use them.
