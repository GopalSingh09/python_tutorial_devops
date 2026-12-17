# Day 1, Part 2: `print()`, Comments and Basic Python Syntax

## What you will learn

In this part, you will learn how to display information in Python and
how to write code in a clear and correct way.

By the end, you should be able to:

-   Use `print()` to display text, numbers and calculation results.
-   Print more than one value.
-   Write comments to explain your code.
-   Understand some basic Python writing rules.
-   Recognise and fix a few common syntax mistakes.

------------------------------------------------------------------------

## 1. The `print()` function

The `print()` function displays information on the screen.

It is one of the first Python functions you will use. It is helpful when
you want to show a message, display a result or check what your program
is doing.

### Printing text

To display text, place it inside quotation marks:

``` python
print("Welcome to Python")
```

Output:

``` text
Welcome to Python
```

You can use single or double quotation marks:

``` python
print("Hello")
print('Hello')
```

Both statements display the same output.

### Printing numbers

You can also print numbers directly:

``` python
print(100)
print(45.5)
```

Output:

``` text
100
45.5
```

Notice that numbers do not need quotation marks.

### Printing calculation results

Python can calculate an expression inside `print()` and display the
result:

``` python
print(10 + 20)
print(50 - 15)
print(5 * 4)
```

Output:

``` text
30
35
20
```

Python calculates the expression first and then displays the answer.

### Printing multiple values

You can pass more than one value to `print()`. Separate the values with
commas:

``` python
print("Python", "for", "DevOps")
```

Output:

``` text
Python for DevOps
```

By default, `print()` places a space between values.

Here is another example:

``` python
name = "Anita"
role = "DevOps learner"

print(name, role)
```

Output:

``` text
Anita DevOps learner
```

The values are displayed in the same order in which they are passed to
`print()`.

### Printing labels with values

It is often easier to understand output when it includes a label:

``` python
server_name = "web-01"
environment = "development"

print("Server name:", server_name)
print("Environment:", environment)
```

Output:

``` text
Server name: web-01
Environment: development
```

This style is useful in automation scripts because it makes the result
easier to read.

### Printing an empty line

Calling `print()` without putting anything inside it creates a blank
line:

``` python
print("Server report")
print()
print("Status: Running")
```

Output:

``` text
Server report

Status: Running
```

A blank line can make longer output easier to read.

------------------------------------------------------------------------

## 2. Useful options in `print()`

The `print()` function has a few options that control how the output
appears.

### The `sep` option

When you print multiple values, Python separates them with a space by
default.

You can change that separator using `sep`:

``` python
print("web", "server", "01", sep="-")
```

Output:

``` text
web-server-01
```

Another example:

``` python
print("2026", "12", "17", sep="/")
```

Output:

``` text
2026/12/17
```

Use `sep` when you want to join separate values with a particular
character or text.

### The `end` option

By default, `print()` moves to a new line after displaying its output.

You can change what it adds at the end using `end`:

``` python
print("Hello", end=" ")
print("Python")
```

Output:

``` text
Hello Python
```

Because the first `print()` ends with a space instead of a new line, the
second output appears on the same line.

Another example:

``` python
print("Checking server", end="...")
print("Done")
```

Output:

``` text
Checking server...Done
```

You do not need to use `sep` and `end` in every program. Just understand
what they do and know that they are available.

------------------------------------------------------------------------

## 3. Comments in Python

A comment is a note written inside the code for people to read.

Python ignores comments when it runs the program. Comments do not change
what the program does.

A single-line comment starts with the `#` symbol.

``` python
# This is a comment
print("Learning Python")
```

Output:

``` text
Learning Python
```

The comment is not displayed because Python ignores it.

### Why do we use comments?

Comments can explain:

-   What a section of code is doing.
-   Why a particular value or setting is used.
-   What a script is checking.
-   Any detail that may help another person understand the code.

Example:

``` python
# Store the name of the application
app_name = "payment-service"

# Display the application name
print(app_name)
```

Output:

``` text
payment-service
```

### Comments can also be placed beside code

``` python
retry_count = 3  # Maximum number of retry attempts
```

This is called an inline comment.

### Good comment habits

Write comments that add useful information.

Good example:

``` python
# Check the application status before starting deployment
```

A less useful comment:

``` python
# Set app_status to "running"
app_status = "running"
```

The code already makes that action clear. A comment is more helpful when
it explains something that may not be obvious.

Do not add a comment to every line. Use comments when they make the code
easier to understand.

------------------------------------------------------------------------

## 4. Basic Python syntax rules

Syntax means the rules used to write valid code in a programming
language.

Just as a sentence needs correct spelling and structure, Python code
must follow Python's syntax rules.

Let's look at some important rules.

### Rule 1: Python is case-sensitive

Python treats uppercase and lowercase letters as different characters.

For example:

``` python
name = "Anita"

print(name)
print(Name)
```

The first `print()` works, but the second one causes a `NameError`
because `Name` and `name` are different variable names.

The same applies to Python keywords and function names.

Correct:

``` python
print("Hello")
```

Incorrect:

``` python
Print("Hello")
```

The built-in function is named `print`, with lowercase letters.

### Rule 2: Text needs quotation marks

Text values must be placed inside quotation marks.

Correct:

``` python
print("Hello Python")
print('Hello Python')
```

Incorrect:

``` python
print(Hello Python)
```

Without quotation marks, Python does not understand that `Hello Python`
is meant to be text.

### Rule 3: Opening and closing brackets must match

When you open a bracket, you must close it.

Correct:

``` python
print("Hello")
```

Incorrect:

``` python
print("Hello"
```

The second example is missing a closing parenthesis, so Python reports a
`SyntaxError`.

### Rule 4: Indentation means spaces at the beginning of a line

Indentation is the space added before code on a line.

For example:

``` python
print("First line")
print("Second line")
```

Both statements start at the same position, so they are at the same
indentation level.

Indentation becomes especially important when we learn conditions, loops
and functions. It tells Python which statements belong together.

For now, remember:

-   Keep statements aligned when they belong at the same level.
-   Do not add random spaces at the beginning of lines.
-   When a block of code needs indentation, use consistent spacing. Four
    spaces is the common Python convention.

Example of an indented block:

``` python
if True:
    print("This line is indented")
```

We will study `if` conditions in a later part of the course.

### Rule 5: Spelling matters

Python function names and keywords must be written correctly.

Correct:

``` python
print("Hello")
```

Incorrect:

``` python
pritn("Hello")
```

Python does not automatically guess what you meant.

### Rule 6: Save your file before running it

When you change code in VS Code, save the file before running it.

Use:

-   Windows/Linux: `Ctrl + S`

If you run an older saved version, the output may not reflect your
latest changes.

------------------------------------------------------------------------

## 5. Understanding common errors

An error is a problem Python finds while reading or running your
program.

You will see errors while learning. That is normal. Read the error
message and use it to find the problem.

### SyntaxError

A `SyntaxError` means Python cannot understand the structure of the
code.

Example:

``` python
print("Hello"
```

Problem: The closing parenthesis is missing.

Correct version:

``` python
print("Hello")
```

### NameError

A `NameError` usually means Python cannot find the name you used.

Example:

``` python
print(server_name)
```

If `server_name` was never created, Python does not know what it refers
to.

Correct version:

``` python
server_name = "web-01"
print(server_name)
```

### Common things to check

When your program does not work, check:

1.  Are all quotation marks closed?
2.  Are all brackets closed?
3.  Is the spelling correct?
4.  Did you use the correct uppercase and lowercase letters?
5.  Did you save the file?
6.  Did you create a variable before trying to use it?

Do not panic when you see an error. Debugging, which means finding and
fixing problems in code, is a normal part of programming.

------------------------------------------------------------------------

## 6. Practical example: A simple application message

Let's combine `print()`, comments and basic syntax in one small program.

Create a file named:

``` text
application_message.py
```

Write:

``` python
# Display basic application information

print("APPLICATION INFORMATION")
print("------------------------")

print("Application:", "payment-service")
print("Environment:", "development")
print("Status:", "Running")

print()
print("Application check completed.")
```

Output:

``` text
APPLICATION INFORMATION
------------------------
Application: payment-service
Environment: development
Status: Running

Application check completed.
```

### What does this program do?

-   The comment explains the purpose of the code.
-   The first two `print()` statements display a heading.
-   The next three statements display application information.
-   The empty `print()` creates a blank line.
-   The final statement displays a completion message.

This is a very simple example of the kind of readable output that
automation scripts can produce.

------------------------------------------------------------------------

## 7. Practice exercises

Try these exercises yourself. Type the code in VS Code and run it.

### Exercise 1: Display messages

Create a file named `my_messages.py`.

Display these three messages, each on a separate line:

``` text
Hello!
I am learning Python.
I want to work in DevOps.
```

### Exercise 2: Print numbers and calculations

Write code to display:

-   The number `100`.
-   The result of `25 + 15`.
-   The result of `100 - 40`.
-   The result of `5 * 6`.

### Exercise 3: Print multiple values

Use `print()` to display the following values on one line:

-   `Python`
-   `DevOps`
-   `Automation`

Try using the `sep` option to separate them with a hyphen.

Expected output:

``` text
Python-DevOps-Automation
```

### Exercise 4: Add comments

Create a small program that displays an application name and its
environment.

Add comments to explain what the program is doing.

### Exercise 5: Fix the mistakes

Find and correct the mistakes in this code:

``` python
Print("Welcome to Python")

print("Learning DevOps"

name = "Anita"
print(Name)
```

Check your corrected program by running it.

------------------------------------------------------------------------

## 8. Quick recap

  -----------------------------------------------------------------------
  Concept                             Meaning
  ----------------------------------- -----------------------------------
  `print()`                           Displays information on the screen

  Quotation marks                     Mark text values

  `sep`                               Changes the separator between
                                      printed values

  `end`                               Changes what `print()` adds at the
                                      end

  `#`                                 Starts a single-line comment

  Syntax                              The rules for writing valid Python
                                      code

  Case-sensitive                      Uppercase and lowercase letters are
                                      treated differently

  Indentation                         Spaces at the beginning of a line
                                      that show code structure

  `SyntaxError`                       Python cannot understand the code
                                      structure

  `NameError`                         Python cannot find a name that was
                                      used
  -----------------------------------------------------------------------

## 9. What you should be comfortable with

Before moving to the next part, make sure you can:

-   Use `print()` to display text and numbers.
-   Print the result of a calculation.
-   Print multiple values.
-   Understand the basic purpose of `sep` and `end`.
-   Write a comment using `#`.
-   Explain why Python is case-sensitive.
-   Recognise missing quotation marks or brackets.
-   Understand why indentation matters.
-   Read a simple error message and check your code.

**Remember:** The goal is not to memorise every option of `print()`. The
goal is to become comfortable writing simple Python statements and
understanding what they do.
