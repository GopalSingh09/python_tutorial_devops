# Day 1, Part 3: Variables in Python

## What you will learn

In this part, you will learn how Python stores information so that your
program can use it later.

By the end, you should be able to:

-   Explain what a variable is.
-   Create a variable and give it a value.
-   Read and use a variable in your program.
-   Change the value stored in a variable.
-   Choose clear and meaningful variable names.
-   Follow Python's variable naming rules.

------------------------------------------------------------------------

## 1. What is a variable?

A variable is a name that refers to a value stored by a program.

Think of a variable as a labelled box. The label helps you identify the
information stored inside it.

For example:

``` python
server_name = "web-server-01"
```

Here:

-   `server_name` is the variable name.
-   `"web-server-01"` is the value.
-   `=` is the assignment operator. It assigns the value to the
    variable.

You can read this statement as:

"Store the value `web-server-01` under the name `server_name`."

### Use a variable

Once you have created a variable, you can use its name to access the
value.

``` python
server_name = "web-server-01"

print(server_name)
```

Output:

``` text
web-server-01
```

Python looks up the value associated with `server_name` and displays it.

You do not need to write the same value again and again. You can use the
variable name wherever you need that value.

------------------------------------------------------------------------

## 2. Create variables

To create a variable, write a name, followed by `=`, followed by the
value you want to store.

``` python
application_name = "payment-service"
environment = "development"
server_count = 3
```

You can create multiple variables in the same program.

``` python
application_name = "payment-service"
environment = "development"
server_count = 3

print(application_name)
print(environment)
print(server_count)
```

Output:

``` text
payment-service
development
3
```

Each variable has its own name and value.

### A variable does not need a special declaration

In Python, you do not normally need to declare a variable's type before
assigning a value.

For example:

``` python
server_name = "web-01"
```

Python creates the variable when it runs the assignment statement.

We will study the different kinds of values, called data types, in the
next part.

------------------------------------------------------------------------

## 3. Variables can change

A variable can be assigned a new value later in the program.

``` python
environment = "development"

print(environment)

environment = "production"

print(environment)
```

Output:

``` text
development
production
```

What happened?

1.  First, `environment` was assigned the value `"development"`.
2.  Python displayed that value.
3.  Then, the same variable was assigned `"production"`.
4.  Python displayed the new value.

The second assignment replaces the value that was previously stored
under that variable name.

### Another example

``` python
server_count = 2

print(server_count)

server_count = 5

print(server_count)
```

Output:

``` text
2
5
```

The variable now refers to the latest assigned value.

This is useful in automation because information can change while a
script is running.

For example, a script might start with a count of zero and increase the
count as it finds servers.

------------------------------------------------------------------------

## 4. Use variables in calculations

Variables can be used in expressions and calculations.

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

Python uses the values stored in `total_servers` and `failed_servers`,
subtracts them and stores the result in `healthy_servers`.

You can also update a variable using its current value:

``` python
retry_count = 1

retry_count = retry_count + 1

print(retry_count)
```

Output:

``` text
2
```

The right side is calculated first. Python takes the current value of
`retry_count`, adds one and assigns the result back to the same
variable.

A shorter way to write this is:

``` python
retry_count = 1

retry_count += 1

print(retry_count)
```

`+=` means "add this value to the current value and assign the result
back."

You may also see:

``` python
server_count += 1
server_count -= 1
```

These mean increase and decrease the current value by one.

------------------------------------------------------------------------

## 5. Naming variables

A variable name should explain what information it stores.

Compare these examples:

### Clear variable names

``` python
server_name = "web-01"
disk_usage = 80
is_server_running = True
```

### Unclear variable names

``` python
x = "web-01"
a = 80
z = True
```

The shorter names may work, but they do not tell another developer what
the values represent.

Meaningful names make code easier to read, understand, debug and
maintain.

This is especially important in DevOps, where scripts may be used by
other team members or run automatically in pipelines.

### Examples of useful names in DevOps

``` python
application_name = "payment-service"
server_ip = "192.168.1.10"
environment = "staging"
cpu_usage = 65
backup_completed = False
retry_count = 3
```

The names describe what each value represents.

------------------------------------------------------------------------

## 6. Rules for naming variables

Python has rules for variable names.

### Rule 1: A name can contain letters, numbers and underscores

Valid:

``` python
server_name = "web-01"
server1 = "web-01"
server_1 = "web-01"
```

### Rule 2: A name cannot start with a number

Valid:

``` python
server1 = "web-01"
```

Invalid:

``` python
1server = "web-01"
```

A variable name can contain a number, but the first character cannot be
a number.

### Rule 3: Spaces are not allowed in variable names

Invalid:

``` python
server name = "web-01"
```

Use an underscore instead:

``` python
server_name = "web-01"
```

### Rule 4: Variable names are case-sensitive

Python treats uppercase and lowercase letters as different.

``` python
server_name = "web-01"
Server_Name = "db-01"

print(server_name)
print(Server_Name)
```

Output:

``` text
web-01
db-01
```

These are two different variables.

### Rule 5: Do not use Python keywords as variable names

Python has special reserved words, such as `if`, `for`, `while` and
`class`.

Do not use these words as variable names.

Invalid:

``` python
for = "web-01"
```

Choose another name:

``` python
server_name = "web-01"
```

------------------------------------------------------------------------

## 7. Recommended naming style: snake_case

Python commonly uses a naming style called `snake_case`.

In this style:

-   Use lowercase letters.
-   Separate words with underscores.
-   Choose names that describe the stored information.

Examples:

``` python
server_name = "web-01"
application_status = "running"
maximum_retry_count = 3
is_backup_complete = True
```

Avoid names that are too short or difficult to understand.

For this course, use `snake_case` for normal variable names.

------------------------------------------------------------------------

## 8. Variables in a DevOps example

Imagine that a team wants to prepare a small report about an
application.

We can store the application's details in variables:

``` python
application_name = "payment-service"
environment = "production"
server_name = "web-01"
server_status = "running"
cpu_usage = 72

print("Application:", application_name)
print("Environment:", environment)
print("Server:", server_name)
print("Status:", server_status)
print("CPU usage:", cpu_usage)
```

Output:

``` text
Application: payment-service
Environment: production
Server: web-01
Status: running
CPU usage: 72
```

### Why are variables useful here?

Suppose the application moves from production to staging.

We can change:

``` python
environment = "production"
```

to:

``` python
environment = "staging"
```

We do not need to rewrite every statement that uses the environment. The
program uses the updated value wherever the variable appears.

This makes programs easier to update and maintain.

------------------------------------------------------------------------

## 9. Common beginner mistakes

  ------------------------------------------------------------------------------
  Mistake                     Why it is a problem     Correct approach
  --------------------------- ----------------------- --------------------------
  `1server = "web-01"`        A variable name cannot  `server1 = "web-01"`
                              start with a number     

  `server name = "web-01"`    Spaces are not allowed  `server_name = "web-01"`
                              in variable names       

  Creating `server_name` but  Python is               Use the exact same
  printing `Server_Name`      case-sensitive          spelling and case

  Using `print(server_name)`  The variable has not    Assign a value before
  before assigning it         been created yet        using it

  Using unclear names such as The purpose of the      Use meaningful names
  `x` or `a`                  value is difficult to   
                              understand              

  Writing                     `==` compares values;   Use
  `server_name == "web-01"`   it does not assign them `server_name = "web-01"`
  when you want to assign a                           
  value                                               
  ------------------------------------------------------------------------------

------------------------------------------------------------------------

## 10. Practice exercises

Try these exercises yourself. Create a separate Python file for each
exercise and run it.

### Exercise 1: Create basic variables

Create a file named `my_details.py`.

Create variables for:

-   Your name.
-   Your learning goal.
-   Your current role or previous work background.

Print all three values.

### Exercise 2: Application information

Create a file named `application_details.py`.

Create variables for:

-   Application name.
-   Environment.
-   Server name.
-   Server status.

Print the information using labels.

### Exercise 3: Change a variable

Create a variable named `environment` and assign it `"development"`.

Print the value.

Then change it to `"production"` and print it again.

Observe the output.

### Exercise 4: Server count calculation

Create these variables:

``` python
total_servers = 10
failed_servers = 2
```

Create another variable called `healthy_servers` and calculate the
number of healthy servers.

Print the result.

### Exercise 5: Update a retry count

Start with:

``` python
retry_count = 1
```

Increase the value by one using `+=`.

Print the updated value.

Repeat the increase two more times.

### Exercise 6: Fix the variable names

Find and correct the invalid variable names:

``` python
1server = "web-01"
server name = "db-01"
for = 3
```

Use valid, meaningful names and print their values.

------------------------------------------------------------------------

## 11. Quick recap

  -----------------------------------------------------------------------
  Concept                             Meaning
  ----------------------------------- -----------------------------------
  Variable                            A name used to refer to a stored
                                      value

  Assignment (`=`)                    Assigns a value to a variable

  Variable value                      The information stored under a
                                      variable name

  Reassignment                        Giving an existing variable a new
                                      value

  `+=`                                Adds to the current value and
                                      assigns the result back

  `snake_case`                        A naming style that uses lowercase
                                      words separated by underscores

  Case-sensitive                      Uppercase and lowercase letters are
                                      treated differently
  -----------------------------------------------------------------------

## 12. What you should be comfortable with

Before moving to the next part, make sure you can:

-   Explain what a variable is.
-   Create a variable and assign a value.
-   Print a variable's value.
-   Change a variable's value.
-   Use variables in simple calculations.
-   Choose meaningful variable names.
-   Follow Python's variable naming rules.
-   Recognise the difference between `=` and `==`.

**Remember:** Variables help us store information and reuse it
throughout a program. Clear variable names make your Python scripts
easier for you and other developers to understand.
