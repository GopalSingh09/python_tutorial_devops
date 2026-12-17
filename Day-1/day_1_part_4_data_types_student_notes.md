# Day 1, Part 4: Data Types in Python

## What you will learn

A data type tells Python what kind of value a variable contains.

In this part, you will learn the four basic data types used throughout
this course and understand why Python treats text and numbers
differently.

By the end, you should be able to:

-   Explain what a data type is.
-   Recognise strings, integers, floats and Booleans.
-   Check a value's type using `type()`.
-   Understand the difference between `"100"` and `100`.
-   Understand what happens when you combine strings and numbers.
-   Recognise a common `TypeError` caused by mixing incompatible types.

------------------------------------------------------------------------

## 1. What is a data type?

A data type tells Python what kind of value is stored in a variable.

For example:

``` python
server_name = "web-01"
server_count = 5
cpu_usage = 45.5
is_server_running = True
```

These variables contain different kinds of values:

-   `server_name` contains text.
-   `server_count` contains a whole number.
-   `cpu_usage` contains a decimal number.
-   `is_server_running` contains a true-or-false value.

Python treats these values differently because they have different data
types.

The four basic types we will learn here are:

  Data type   Python name   Example
  ----------- ------------- ------------
  String      `str`         `"web-01"`
  Integer     `int`         `5`
  Float       `float`       `45.5`
  Boolean     `bool`        `True`

------------------------------------------------------------------------

## 2. String (`str`)

A string is text. It can contain letters, words, numbers written as
text, spaces and special characters.

Strings are written inside quotation marks.

``` python
server_name = "web-01"
environment = "staging"
application_name = "payment-service"
```

You can use either single or double quotation marks:

``` python
first_message = "Hello Python"
second_message = 'Hello Python'
```

Both create strings.

### Important: Numbers inside quotation marks are still text

``` python
server_id = "100"
```

Even though `100` looks like a number, it is a string because it is
inside quotation marks.

This matters when you want to perform calculations. Python does not
automatically treat every string containing digits as a number.

We will see what happens when we combine strings and numbers later in
this part.

### Strings can contain spaces

``` python
status_message = "The server is running"
```

The complete sentence is one string.

------------------------------------------------------------------------

## 3. Integer (`int`)

An integer is a whole number without a decimal point.

Examples:

``` python
server_count = 5
retry_count = 3
failed_servers = 0
temperature = -2
```

Integers can be positive, negative or zero.

They are useful when working with counts, IDs that are truly numeric,
retry limits and other whole-number values.

### Integer calculations

Python can perform normal arithmetic with integers:

``` python
total_servers = 10
failed_servers = 2

healthy_servers = total_servers - failed_servers

print(healthy_servers)
```

Output:

``` text
8
```

Both values are integers, so Python can subtract them.

------------------------------------------------------------------------

## 4. Float (`float`)

A float is a number that contains a decimal point.

Examples:

``` python
cpu_usage = 45.5
response_time = 1.25
memory_usage = 72.8
```

Floats are useful for measurements that may contain decimal values, such
as CPU usage, response time and memory percentages.

### Float calculations

``` python
first_value = 10.5
second_value = 2.5

result = first_value + second_value

print(result)
```

Output:

``` text
13.0
```

Python returns a float because the values used in the calculation are
floats.

------------------------------------------------------------------------

## 5. Boolean (`bool`)

A Boolean represents one of two values:

``` python
True
False
```

Notice that the first letter is uppercase. In Python, write `True` and
`False`, not `true` and `false`.

Examples:

``` python
is_server_running = True
backup_completed = False
deployment_successful = True
```

Booleans are useful when a program needs to represent a yes-or-no
condition.

For example:

-   Is the server running?
-   Did the backup complete?
-   Was the deployment successful?
-   Is a configuration file available?

A Boolean is not the same as the text `"True"`.

``` python
is_running = True
status_text = "True"
```

The first value is a Boolean. The second value is a string.

------------------------------------------------------------------------

## 6. Check a data type using `type()`

Python has a built-in function called `type()`.

It tells you the type of a value.

Example:

``` python
server_name = "web-01"
server_count = 5
cpu_usage = 45.5
is_running = True

print(type(server_name))
print(type(server_count))
print(type(cpu_usage))
print(type(is_running))
```

Output:

``` text
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

This tells us:

-   `server_name` is a string.
-   `server_count` is an integer.
-   `cpu_usage` is a float.
-   `is_running` is a Boolean.

You can also check a value directly:

``` python
print(type("hello"))
print(type(100))
print(type(10.5))
print(type(False))
```

------------------------------------------------------------------------

## 7. An important difference: `"100"` and `100`

These two values look similar, but they have different data types.

``` python
a = "100"
b = 100

print(type(a))
print(type(b))
```

Output:

``` text
<class 'str'>
<class 'int'>
```

Why?

-   `"100"` is inside quotation marks, so Python treats it as text.
-   `100` has no quotation marks, so Python treats it as an integer.

This difference affects what you can do with the values.

### Example: Adding two integers

``` python
a = 10
b = 20

print(a + b)
```

Output:

``` text
30
```

Python adds the numbers.

### Example: Joining two strings

``` python
a = "Hello"
b = "Python"

print(a + b)
```

Output:

``` text
HelloPython
```

Python joins the two strings. This is called string concatenation.

If you want a space between the words, include it:

``` python
a = "Hello"
b = "Python"

print(a + " " + b)
```

Output:

``` text
Hello Python
```

### What happens when we add an integer and a string?

Consider this code:

``` python
a = 100
b = "200"

print(a + b)
```

This causes an error similar to:

``` text
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

Why does this happen?

-   `a` is an integer.
-   `b` is a string.
-   Python understands that `+` means addition for numbers and joining
    for strings.
-   But it does not automatically decide whether you want to add the
    number `100` to the number `200`, or join the text `"100"` and
    `"200"`.

So Python raises a `TypeError`. A `TypeError` means an operation was
used with a type that does not support that operation.

### How can we fix it?

It depends on what result we want.

**Option 1: If we want to add the numbers**

Convert the string into an integer:

``` python
a = 100
b = "200"

result = a + int(b)

print(result)
```

Output:

``` text
300
```

**Option 2: If we want to join them as text**

Convert the integer into a string:

``` python
a = 100
b = "200"

result = str(a) + b

print(result)
```

Output:

``` text
100200
```

The correct choice depends on the task. If you want a mathematical
result, use numbers. If you want to build a text message, use strings.

We will study type conversion in more detail in the next part.

------------------------------------------------------------------------

## 8. More examples of working with different types

It is useful to understand what Python does with common combinations.

### Integer + integer

``` python
print(10 + 5)
```

Output:

``` text
15
```

The numbers are added.

### Float + float

``` python
print(10.5 + 2.5)
```

Output:

``` text
13.0
```

The decimal numbers are added.

### Integer + float

``` python
print(10 + 2.5)
```

Output:

``` text
12.5
```

Python can combine an integer and a float in arithmetic. The result is a
float.

### String + string

``` python
print("DevOps" + " " + "Python")
```

Output:

``` text
DevOps Python
```

The strings are joined.

### String + integer

``` python
print("Server count: " + 5)
```

This causes a `TypeError` because Python cannot directly join a string
and an integer using `+`.

You can fix it by converting the integer to a string:

``` python
print("Server count: " + str(5))
```

Output:

``` text
Server count: 5
```

An easier way to display labels and values is to pass them as separate
arguments to `print()`:

``` python
server_count = 5

print("Server count:", server_count)
```

Output:

``` text
Server count: 5
```

Python's `print()` function automatically displays the values with a
space between them.

### String multiplied by an integer

Python also allows a string to be repeated using `*` and an integer:

``` python
print("Hi " * 3)
```

Output:

``` text
Hi Hi Hi
```

This repeats the string three times. It does not multiply text
mathematically.

------------------------------------------------------------------------

## 9. A small DevOps example

Imagine that we want to display information about a server.

``` python
server_name = "web-01"
server_count = 3
cpu_usage = 65.5
is_server_running = True

print("Server name:", server_name)
print("Number of servers:", server_count)
print("CPU usage:", cpu_usage)
print("Server running:", is_server_running)
```

Output:

``` text
Server name: web-01
Number of servers: 3
CPU usage: 65.5
Server running: True
```

Each variable stores a different type of information.

  Variable              Value        Data type
  --------------------- ------------ -----------
  `server_name`         `"web-01"`   String
  `server_count`        `3`          Integer
  `cpu_usage`           `65.5`       Float
  `is_server_running`   `True`       Boolean

This is a simple example of how a script can store and display server
information.

------------------------------------------------------------------------

## 10. Common beginner mistakes

  -----------------------------------------------------------------------
  Mistake                 Why it happens          What to remember
  ----------------------- ----------------------- -----------------------
  `age = "25"`            The value is stored as  Quotation marks make it
                          text                    a string

  `age = 25`              The value is stored as  No quotation marks
                          a number                means an integer here

  `True` written as       Python uses a capital   Write `True` or `False`
  `true`                  first letter            

  `"100" + 100`           A string and integer    Convert one value if
                          are being combined      the task requires it

  `int("hello")`          The text does not       Only convert suitable
                          contain a valid integer numeric text

  Using a decimal when a  The value is a float    Choose the type that
  whole-number count is   rather than an integer  matches the information
  expected                                        
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 11. Practice exercises

Create a Python file named `data_types_practice.py` and try these
exercises.

### Exercise 1: Identify the data types

Create these variables:

``` python
application = "payment-service"
server_count = 4
cpu_usage = 72.5
backup_completed = False
```

Print the type of each variable using `type()`.

### Exercise 2: Text or number?

Create these two variables:

``` python
a = "50"
b = 50
```

Print the type of each variable.

Explain why their types are different.

### Exercise 3: Understand the plus operator

Run each example separately and observe the result:

``` python
print(10 + 20)
print("10" + "20")
print(10 + 2.5)
```

Write down what each result means.

### Exercise 4: Find and fix the error

This code produces a `TypeError`:

``` python
server_count = 5

print("Total servers: " + server_count)
```

Fix it in two ways:

1.  Use `str()` to convert the number into text.
2.  Pass the label and number as separate values to `print()`.

### Exercise 5: Server information

Create variables for:

-   Server name.
-   Environment.
-   CPU usage.
-   Number of running services.
-   Whether the server is running.

Choose an appropriate data type for each value.

Print all the information and print the type of each variable.

------------------------------------------------------------------------

## 12. Quick recap

  Data type   Meaning               Example
  ----------- --------------------- ----------------
  `str`       Text                  `"production"`
  `int`       Whole number          `10`
  `float`     Decimal number        `45.5`
  `bool`      True-or-false value   `True`

Important points:

-   Quotation marks make a value a string.
-   Integers are whole numbers.
-   Floats contain decimal values.
-   Booleans are written as `True` and `False`.
-   Use `type()` to check a value's data type.
-   `int + int` performs addition.
-   `str + str` joins text.
-   `int + str` using `+` causes a `TypeError`.
-   Use conversion when you need to change a value from one type to
    another.

## 13. What you should be comfortable with

Before moving to the next part, make sure you can:

-   Identify strings, integers, floats and Booleans.
-   Explain the difference between `"100"` and `100`.
-   Check a variable's type using `type()`.
-   Explain why adding a string and an integer causes a `TypeError`.
-   Decide whether you need a numeric calculation or text concatenation.
-   Display strings and numbers together using `print()`.

**Remember:** Choosing the correct data type is important. Python needs
to know whether it is working with text, numbers or true-or-false values
so that it can perform the correct operation.
