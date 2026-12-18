# Day 2 – Part 6: Advanced Python Concepts

This part introduces Python concepts that help you write cleaner, more reusable, and more efficient programs. These topics are especially useful when building larger automation scripts, processing files and data, creating reusable utilities, and working with APIs or infrastructure tools.

The topics build on functions, collections, loops, and error handling from the earlier parts.

## Learning Objectives

By the end of this part, you should be able to:

- Explain how Python names refer to objects.
- Distinguish mutable and immutable objects.
- Understand object identity and the difference between `is` and `==`.
- Explain shallow copy and deep copy.
- Avoid the mutable default argument problem.
- Use `*args`, `**kwargs`, unpacking, and keyword-only parameters.
- Understand LEGB scope, `global`, `nonlocal`, and closures.
- Use comprehensions and generator expressions.
- Choose suitable built-in collections for common tasks.
- Explain the iterator protocol and create a custom iterator.
- Create generators with `yield` and understand lazy evaluation.
- Use function decorators, including decorators with arguments.
- Use context managers for reliable setup and cleanup.
- Raise, handle, and chain exceptions appropriately.
- Understand EAFP and LBYL programming styles.

---

# 1. Python Data Model: Objects, Names, and References

## 1.1 Everything in Python Is an Object

In Python, values are objects. This includes integers, strings, lists, dictionaries, functions, and even classes.

Every object has three important characteristics:

1. **Identity:** Which exact object it is.
2. **Type:** What kind of object it is.
3. **Value or state:** The data it currently contains.

Example:

```python
age = 25
name = "Python"
numbers = [10, 20, 30]

print(type(age))
print(type(name))
print(type(numbers))
```

Output:

```text
<class 'int'>
<class 'str'>
<class 'list'>
```

The `type()` function tells us the type of an object.

## 1.2 A Variable Name Refers to an Object

A variable name is a reference to an object. Assignment does not always create a separate copy of the object.

```python
a = [10, 20]
b = a

b.append(30)

print(a)
print(b)
```

Output:

```text
[10, 20, 30]
[10, 20, 30]
```

Both `a` and `b` refer to the same list object. When the list is changed through `b`, the change is visible through `a` too.

Think of it as two labels pointing to one object:

```text
a --------\
           >---- [10, 20, 30]
b --------/
```

### Assignment does not automatically copy

```python
first = [1, 2, 3]
second = first
third = first.copy()

second.append(4)

print(first)
print(second)
print(third)
```

Output:

```text
[1, 2, 3, 4]
[1, 2, 3, 4]
[1, 2, 3]
```

- `second = first` makes `second` refer to the same list.
- `first.copy()` creates a new outer list, so `third` is separate.

This example uses a list of simple values. Nested objects need a little more care, as explained in the shallow-copy and deep-copy section.

## 1.3 Object Identity and `id()`

The built-in `id()` function returns an integer that identifies an object's identity during its lifetime.

```python
a = [1, 2]
b = a
c = [1, 2]

print(id(a) == id(b))
print(id(a) == id(c))
```

Output:

```text
True
False
```

`a` and `b` refer to the same object. `c` is a separate list containing equal values.

The exact numbers returned by `id()` may differ between program runs. In CPython, the value is commonly related to the object's memory address, but code should not depend on that implementation detail.

## 1.4 Mutable and Immutable Objects

An object is **mutable** when its contents can be changed after it is created.

Common mutable built-in types include:

- `list`
- `dict`
- `set`
- `bytearray`

An object is **immutable** when its value cannot be changed after it is created.

Common immutable built-in types include:

- `int`, `float`, and `bool`
- `str`
- `tuple` (its element references cannot be replaced)
- `bytes`
- `frozenset`

### Mutable example: list

```python
numbers = [1, 2, 3]
numbers.append(4)

print(numbers)
```

Output:

```text
[1, 2, 3, 4]
```

The existing list is changed.

### Immutable example: string

```python
name = "Python"
name = name + " Developer"

print(name)
```

Output:

```text
Python Developer
```

Strings are immutable. The expression creates a new string, and the name `name` is rebound to refer to that new string.

A name can be rebound even when the object it previously referred to is immutable.

### Important detail about tuples

A tuple cannot have its element references replaced, but it can contain a mutable object.

```python
data = ([1, 2], "hello")

data[0].append(3)

print(data)
```

Output:

```text
([1, 2, 3], 'hello')
```

The inner list changed. The tuple itself still refers to the same inner list and string.

This assignment is not allowed:

```python
# data[0] = [5, 6]
```

It raises `TypeError` because a tuple's element references cannot be reassigned.

**Remember:** A tuple is immutable in its own structure, but that does not make every object nested inside it immutable.

## 1.5 `==` Versus `is`

These operators answer different questions.

- `==` checks whether two objects have equal values.
- `is` checks whether two references point to the exact same object.

### `==` checks value equality

```python
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)
```

Output:

```text
True
```

The lists contain equal values.

### `is` checks identity

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a is b)
print(a is c)
```

Output:

```text
False
True
```

`a` and `b` are separate list objects. `a` and `c` refer to the same object.

### When should you use `is`?

Use `is` when object identity matters. A common and recommended use is checking for `None`.

```python
result = None

if result is None:
    print("No result was returned.")
```

Use `==` for normal value comparisons, including numbers and strings.

### Why should you not use `is` for numbers or strings?

Some Python implementations, especially CPython, may reuse certain immutable objects as an optimisation. This is sometimes called interning or object caching.

```python
a = 10
b = 10

print(a == b)
print(a is b)
```

The first result is reliably `True`. The identity result may also be `True` in some situations, but code must not depend on it.

**Rules to remember:**

- `==` means "Do these values compare as equal?"
- `is` means "Are these references to the same object?"
- Interning is an optimisation, not a comparison technique.
- Prefer `value is None` for checking `None`.

## 1.6 Shallow Copy Versus Deep Copy

Copying becomes more important when a collection contains other collections.

Consider this nested list:

```python
original = [[1, 2], [3, 4]]
```

It contains an outer list with two inner lists.

### Shallow copy

A shallow copy creates a new outer object, but references to nested objects are still shared.

Use the `copy` module:

```python
import copy

original = [[1, 2], [3, 4]]
shallow = copy.copy(original)

print(original is shallow)
print(original[0] is shallow[0])
```

Output:

```text
False
True
```

The outer lists are different, but their first inner list is the same object.

Changing the outer list is independent:

```python
shallow.append([5, 6])

print(original)
```

Output:

```text
[[1, 2], [3, 4]]
```

Changing a shared inner list affects both:

```python
shallow[0].append(99)

print(original)
print(shallow)
```

Output:

```text
[[1, 2, 99], [3, 4]]
[[1, 2, 99], [3, 4], [5, 6]]
```

Other common shallow-copy forms for lists include:

```python
a = [1, 2, 3]

b = a.copy()
c = a[:]
d = list(a)
```

### Deep copy

A deep copy recursively copies nested objects where supported.

```python
import copy

original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)

print(original is deep)
print(original[0] is deep[0])
```

Output:

```text
False
False
```

The outer list and its inner lists are separate objects.

```python
deep[0].append(99)

print(original)
print(deep)
```

Output:

```text
[[1, 2], [3, 4]]
[[1, 2, 99], [3, 4]]
```

### Shallow copy and deep copy comparison

| Feature | Shallow copy | Deep copy |
|---|---|---|
| Creates a new outer object | Yes | Yes |
| Recursively copies nested objects | No | Yes, where supported |
| Shares nested mutable objects | Usually | Usually not |
| Typical cost | Lower | Can be higher |
| Function | `copy.copy()` | `copy.deepcopy()` |

Use a shallow copy when you need a new outer collection and sharing inner objects is acceptable.

Use a deep copy when nested mutable objects must be independent. Deep copying can use more time and memory, and may not be meaningful for resources such as sockets or open file handles.

## 1.7 Practice: Predict the Output

Before running this code, write down what you think each list will contain.

```python
import copy

a = [[1, 2], [3, 4]]
b = copy.copy(a)
c = copy.deepcopy(a)

b[0].append(5)
c[1].append(6)

print(a)
print(b)
print(c)
```

Then run it and compare your prediction with the actual output.

---

# 2. Advanced Function Arguments

## 2.1 The Mutable Default Argument Problem

A default parameter value is evaluated once when the function is defined, not each time the function is called.

This can cause surprising behaviour when the default value is mutable, such as a list or dictionary.

### The surprising example

```python
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("apple"))
print(add_item("banana"))
print(add_item("mango"))
```

Output:

```text
['apple']
['apple', 'banana']
['apple', 'banana', 'mango']
```

Why does this happen?

Python creates the default list when it defines the function. The same list is reused by each call that does not provide an `items` argument.

### The recommended pattern: use `None`

```python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items

print(add_item("apple"))
print(add_item("banana"))
```

Output:

```text
['apple']
['banana']
```

A new list is created for each call that does not supply a list.

If the caller provides a list, the function uses that list:

```python
my_items = ["orange"]

add_item("apple", my_items)

print(my_items)
```

Output:

```text
['orange', 'apple']
```

Mutable defaults are not always wrong. They can be intentional, but that behaviour should be clear. For ordinary function arguments, using `None` is usually safer.

**Interview-ready explanation:** Default values are evaluated once when a function is defined. A mutable default can therefore retain changes between calls. A common solution is to use `None` and create a fresh list or dictionary inside the function.

## 2.2 `*args`: Accepting Extra Positional Arguments

`*args` collects extra positional arguments into a tuple.

The name `args` is only a naming convention. The `*` is what performs the collection.

```python
def add_numbers(*args):
    print(args)
    print(type(args))
    return sum(args)

print(add_numbers(10, 20, 30))
```

Output:

```text
(10, 20, 30)
<class 'tuple'>
60
```

The function can accept different numbers of positional arguments:

```python
print(add_numbers(5, 10))
print(add_numbers(1, 2, 3, 4, 5))
```

## 2.3 `**kwargs`: Accepting Extra Keyword Arguments

`**kwargs` collects extra keyword arguments into a dictionary.

Again, `kwargs` is a convention. The double asterisk performs the collection.

```python
def show_user(**kwargs):
    print(kwargs)
    print(type(kwargs))

show_user(name="Alex", role="Developer", experience=2)
```

Output:

```text
{'name': 'Alex', 'role': 'Developer', 'experience': 2}
<class 'dict'>
```

This is useful when a function needs to accept optional named settings.

## 2.4 Using Normal Parameters, `*args`, and `**kwargs`

A function can combine required parameters with extra positional and keyword arguments.

```python
def create_user(user_id, *roles, **details):
    print("User ID:", user_id)
    print("Roles:", roles)
    print("Details:", details)

create_user(
    101,
    "developer",
    "admin",
    name="Alex",
    active=True
)
```

Output:

```text
User ID: 101
Roles: ('developer', 'admin')
Details: {'name': 'Alex', 'active': True}
```

Here:

- `user_id` receives the first positional argument.
- `roles` collects the remaining positional arguments into a tuple.
- `details` collects the keyword arguments into a dictionary.

## 2.5 Unpacking Arguments with `*` and `**`

The same symbols can be used when calling a function to unpack existing collections.

### Unpacking a list or tuple

```python
def add(a, b, c):
    return a + b + c

numbers = [10, 20, 30]

print(add(*numbers))
```

Output:

```text
60
```

`add(*numbers)` is equivalent to:

```python
add(10, 20, 30)
```

### Unpacking a dictionary

```python
def create_profile(name, city):
    print(name, city)

profile = {
    "name": "Alex",
    "city": "Delhi"
}

create_profile(**profile)
```

Output:

```text
Alex Delhi
```

The dictionary keys must match valid parameter names unless the function accepts `**kwargs`.

## 2.6 Keyword-Only Arguments

A keyword-only argument must be supplied by its parameter name.

Place `*` in the function definition to mark the parameters that follow it as keyword-only.

```python
def create_account(username, *, is_admin=False):
    print(username, is_admin)

create_account("alex", is_admin=True)
```

Output:

```text
alex True
```

This call is invalid:

```python
# create_account("alex", True)
```

It raises `TypeError` because `is_admin` must be provided by name.

Keyword-only arguments are useful because:

- Function calls are clearer.
- Boolean flags cannot be confused by their position.
- Functions with many options are easier to understand.

### Combined example

```python
def process_request(user_id, *items, timeout=30, **options):
    print("User:", user_id)
    print("Items:", items)
    print("Timeout:", timeout)
    print("Options:", options)

process_request(
    10,
    "file-a",
    "file-b",
    timeout=60,
    retry=True,
    region="ap-south"
)
```

Here, `timeout` is keyword-only because it follows `*items`.

## 2.7 Practice Questions

1. What type of object does `args` collect?
2. What type of object does `kwargs` collect?
3. Are the names `args` and `kwargs` compulsory?
4. What is the difference between collecting arguments and unpacking arguments?
5. Why might a function make a parameter keyword-only?
6. What happens if an unknown keyword is passed to a function that does not accept `**kwargs`?
7. Rewrite a function with a mutable list default so that it uses `None` safely.

---

# 3. Scope: LEGB, `global`, and `nonlocal`

## 3.1 What Is Scope?

Scope describes where a name can be accessed in a program.

Python uses the **LEGB** rule to search for names:

| Letter | Scope | Meaning |
|---|---|---|
| L | Local | Inside the current function |
| E | Enclosing | Inside an outer function containing the current function |
| G | Global | At the module level |
| B | Built-in | Names provided by Python, such as `print`, `len`, and `range` |

Python searches these scopes in that order when resolving a name.

## 3.2 Local Scope

A local variable is created inside a function.

```python
def greet():
    message = "Hello"
    print(message)

greet()
```

Output:

```text
Hello
```

The variable `message` is local to `greet()`. Trying to access it outside the function normally raises `NameError`.

## 3.3 Enclosing Scope

An enclosing variable belongs to an outer function that contains another function.

```python
def outer():
    message = "Hello from outer"

    def inner():
        print(message)

    inner()

outer()
```

Output:

```text
Hello from outer
```

The inner function can read `message` from the enclosing function.

## 3.4 Global Scope

A global variable is defined at the module level, outside functions and classes.

```python
app_name = "Automation Tool"

def show_app():
    print(app_name)

show_app()
```

Output:

```text
Automation Tool
```

The function can read the global variable.

## 3.5 Built-in Scope

Python provides built-in names such as:

- `print()`
- `len()`
- `list()`
- `dict()`
- `sum()`
- `range()`

Avoid using these names as your own variable names because doing so can hide the built-in function or type.

Incorrect style:

```python
# Avoid this:
# list = [1, 2, 3]
```

Better:

```python
numbers = [1, 2, 3]
```

## 3.6 The `global` Keyword

Use `global` when a function needs to rebind a variable defined at module level.

```python
count = 0

def increment():
    global count
    count += 1

increment()

print(count)
```

Output:

```text
1
```

Without `global`, assigning to `count` inside the function would make it a local variable, and reading it before assigning it would cause an error.

Use global state carefully. It can make testing and debugging harder because many functions may change the same value.

## 3.7 The `nonlocal` Keyword

Use `nonlocal` to rebind a variable in the nearest enclosing function scope.

```python
def counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment

my_counter = counter()

print(my_counter())
print(my_counter())
print(my_counter())
```

Output:

```text
1
2
3
```

The inner function changes the `count` variable belonging to `counter()`.

### `global` versus `nonlocal`

- `global` refers to a name at module level.
- `nonlocal` refers to a name in an enclosing function.

## 3.8 Practice Questions

1. What does LEGB stand for?
2. Which scope contains a variable created inside a function?
3. What is the difference between `global` and `nonlocal`?
4. Why should you avoid naming a variable `list` or `sum`?
5. Write a nested function that reads a variable from its enclosing function.
6. Write a counter function that uses `nonlocal` to keep its count between calls.

---

# 4. Closures

## 4.1 What Is a Closure?

A closure is an inner function that remembers variables from its enclosing scope, even after the outer function has finished running.

Example:

```python
def make_multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))
print(triple(5))
```

Output:

```text
10
15
```

How it works:

1. `make_multiplier(2)` runs.
2. It creates the inner function `multiply`.
3. `multiply` refers to the variable `factor`.
4. The inner function is returned.
5. The returned function still remembers the value of `factor`.

The `double` function remembers `2`, while `triple` remembers `3`.

## 4.2 Where Are Closures Useful?

Closures can be useful for:

- Function factories.
- Decorators.
- Small pieces of private state.
- Callbacks.
- Configurable behaviour.

Example of a configurable message prefix:

```python
def make_prefixer(prefix):
    def add_prefix(text):
        return f"{prefix}{text}"

    return add_prefix

error = make_prefixer("ERROR: ")

print(error("Database failed"))
```

Output:

```text
ERROR: Database failed
```

## 4.3 The Late Binding Trap

Closures and lambdas can produce surprising results when they refer to a loop variable.

```python
functions = []

for i in range(3):
    functions.append(lambda: i)

print([fn() for fn in functions])
```

Output:

```text
[2, 2, 2]
```

Why?

The lambdas look up `i` when they are called. By that time, the loop has finished and `i` is `2`.

### Capture the current value using a default argument

```python
functions = []

for i in range(3):
    functions.append(lambda i=i: i)

print([fn() for fn in functions])
```

Output:

```text
[0, 1, 2]
```

The default parameter captures the current value when each lambda is created.

This example connects closures with the default-argument behaviour discussed earlier.

## 4.4 Practice Questions

1. Explain a closure in your own words.
2. Why does the late-binding example return `[2, 2, 2]`?
3. How does `lambda i=i: i` solve the problem?
4. Create a function factory that returns a function for adding a fixed amount to a number.

---

# 5. Comprehensions and Generator Expressions

Comprehensions provide a concise way to create collections from an iterable.

They are often shorter than writing a loop and creating an empty collection manually.

## 5.1 List Comprehension

A list comprehension creates a new list.

Normal loop:

```python
squares = []

for number in range(5):
    squares.append(number * number)

print(squares)
```

Output:

```text
[0, 1, 4, 9, 16]
```

Equivalent list comprehension:

```python
squares = [number * number for number in range(5)]

print(squares)
```

Output:

```text
[0, 1, 4, 9, 16]
```

### List comprehension with a condition

```python
evens = [number for number in range(10) if number % 2 == 0]

print(evens)
```

Output:

```text
[0, 2, 4, 6, 8]
```

General shape:

```python
[expression for item in iterable if condition]
```

The `if` condition is optional.

## 5.2 Dictionary Comprehension

A dictionary comprehension creates a dictionary.

```python
squares = {number: number * number for number in range(5)}

print(squares)
```

Output:

```text
{0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
```

It can also filter items:

```python
scores = {
    "Alex": 90,
    "Sam": 45,
    "Riya": 78
}

passed = {
    name: score
    for name, score in scores.items()
    if score >= 50
}

print(passed)
```

Output:

```text
{'Alex': 90, 'Riya': 78}
```

## 5.3 Set Comprehension

A set comprehension creates a set. A set stores unique values.

```python
numbers = [1, 2, 2, 3, 3, 4]

unique_squares = {number * number for number in numbers}

print(unique_squares)
```

The set contains the unique squared values. Do not rely on a particular display order for set elements.

## 5.4 Generator Expression

A generator expression looks similar to a list comprehension, but uses parentheses instead of square brackets.

```python
squares = (number * number for number in range(5))

print(next(squares))
print(next(squares))
```

Output:

```text
0
1
```

A generator expression produces values lazily, as they are requested, instead of creating the complete list immediately.

### List comprehension versus generator expression

```python
list_squares = [number * number for number in range(1_000_000)]

generator_squares = (
    number * number for number in range(1_000_000)
)
```

- The list comprehension creates and stores all one million results.
- The generator expression produces results progressively when requested.

Use a generator expression when you want lazy processing and do not need all values stored at once.

A generator is normally consumed as you iterate. Once exhausted, it does not restart automatically. A list can be iterated repeatedly.

Avoid very complex nested comprehensions. A normal loop may be easier to read.

## 5.5 Practice Questions

1. Create a list of squares from `1` to `10` using a list comprehension.
2. Create a list containing only even numbers from `1` to `20`.
3. Create a dictionary that maps each number from `1` to `5` to its square.
4. Create a set of unique values from a list containing duplicates.
5. Explain the difference between a list comprehension and a generator expression.
6. When might a normal `for` loop be easier to understand than a comprehension?

---

# 6. Built-in Collections and Their Typical Time Complexity

Choosing the right data structure can make a program simpler and more efficient.

Time complexity describes how the amount of work performed by an operation tends to grow as the amount of data increases.

The notation **O(1)** is commonly called constant time. **O(n)** means the work generally grows in proportion to the number of items. **O(n log n)** describes a common growth rate for efficient comparison sorting.

The complexities below are typical for standard Python implementations. Dictionary and set operations are average-case estimates. Their worst-case behaviour can be slower, for example when hash collisions occur.

## 6.1 List

A list is ordered, mutable, allows duplicates, and supports indexing.

```python
items = [10, 20, 30]

items.append(40)

print(items[0])
```

Output:

```text
10
```

Typical list operation costs:

| Operation | Typical complexity |
|---|---:|
| Access by index, `items[i]` | O(1) |
| Append to the end | O(1) amortised |
| Remove from the end with `pop()` | O(1) |
| Insert at the beginning | O(n) |
| Remove from the beginning with `pop(0)` | O(n) |
| Membership check, `x in items` | O(n) |
| Remove a matching value | O(n) |
| Sorting | O(n log n) worst-case |

**Amortised O(1)** means most append operations take constant time. Occasionally, Python must resize the underlying storage, which costs more. Averaged across many appends, the cost per append remains constant.

Use a list when you need ordered data, indexing, or frequent appends at the end.

## 6.2 Tuple

A tuple is ordered and immutable.

Typical operations:

| Operation | Typical complexity |
|---|---:|
| Access by index | O(1) |
| `len()` | O(1) |
| Membership check | O(n) |
| Iteration | O(n) |

A tuple can be used as a dictionary key only if all of its elements are hashable.

For example, a tuple containing only integers can be a dictionary key. A tuple containing a list cannot, because lists are mutable and unhashable.

## 6.3 Set

A set stores unique hashable values and does not support positional indexing.

```python
seen = {1, 2, 3}

seen.add(4)

print(2 in seen)
```

Output:

```text
True
```

Typical average-case operations:

| Operation | Average complexity |
|---|---:|
| Add an item | O(1) |
| Remove or discard an item | O(1) |
| Membership check | O(1) |
| Iterate over the set | O(n) |

Difference between `remove()` and `discard()`:

- `remove(value)` raises `KeyError` if the value is absent.
- `discard(value)` does not raise an error if the value is absent.

Use sets for uniqueness and fast average-case membership checks.

## 6.4 Dictionary

A dictionary stores key-value pairs. Dictionary keys must be hashable.

```python
user = {
    "name": "Alex",
    "role": "Developer"
}

print(user["name"])

user["city"] = "Delhi"
```

Typical average-case operations:

| Operation | Average complexity |
|---|---:|
| Read by key | O(1) |
| Insert or update by key | O(1) |
| Delete by key | O(1) |
| Membership check by key | O(1) |
| Iterate through items | O(n) |

Use dictionaries for key-based lookup, grouping, counting, and mappings.

## 6.5 `collections.deque`

A deque is a double-ended queue. It is designed for efficient operations at both ends.

```python
from collections import deque

queue = deque()

queue.append("task-1")
queue.append("task-2")

print(queue.popleft())
```

Output:

```text
task-1
```

Typical operation costs:

| Operation | Typical complexity |
|---|---:|
| `append()` / `appendleft()` | O(1) |
| `pop()` / `popleft()` | O(1) |
| Index near either end | O(1) |
| Index near the middle | O(n) |

Use `deque` for queues, breadth-first search, sliding windows, and tasks that add or remove items at both ends.

Avoid repeatedly using `list.pop(0)` for a queue because the remaining list items must shift.

## 6.6 `collections.Counter`

`Counter` counts occurrences of hashable items.

```python
from collections import Counter

letters = ["a", "b", "a", "c", "b", "a"]

counts = Counter(letters)

print(counts)
print(counts["a"])
print(counts.most_common(2))
```

Example output:

```text
Counter({'a': 3, 'b': 2, 'c': 1})
3
[('a', 3), ('b', 2)]
```

Useful methods:

- `most_common(n)`: returns the most frequent entries.
- `update(iterable)`: adds counts.
- `subtract(iterable)`: subtracts counts.

Counting `n` items is typically O(n) average-case, with O(k) storage for `k` unique values.

Use `Counter` for frequency counting and tasks such as finding repeated values or checking character frequencies.

## 6.7 `collections.defaultdict`

A `defaultdict` creates a default value automatically when a missing key is accessed.

```python
from collections import defaultdict

groups = defaultdict(list)

groups["developers"].append("Alex")
groups["developers"].append("Sam")
groups["testers"].append("Riya")

print(groups)
```

A normal dictionary would require checking whether a key exists and creating a list before appending to it.

Other common patterns:

```python
from collections import defaultdict

counts = defaultdict(int)
counts["python"] += 1

groups = defaultdict(set)
groups["team-a"].add("member-1")
```

Common uses:

- `defaultdict(list)` for grouping items.
- `defaultdict(int)` for counting.
- `defaultdict(set)` for storing unique values in groups.

**Important:** Accessing a missing key in a `defaultdict` can create that key. This differs from using `dict.get()`, which does not add a missing key.

## 6.8 Choosing a Collection

| Requirement | Suitable structure |
|---|---|
| Ordered items with indexing | `list` |
| Fixed, immutable sequence | `tuple` |
| Unique values and membership checks | `set` |
| Key-value lookup | `dict` |
| Efficient operations at both ends | `collections.deque` |
| Counting occurrences | `collections.Counter` |
| Grouping with automatic default values | `collections.defaultdict` |

---

# 7. Iterators and the Iterator Protocol

## 7.1 Iterable Versus Iterator

An **iterable** is an object that can provide an iterator.

An **iterator** is an object that produces values one at a time.

Examples of common iterables include:

- Lists
- Tuples
- Strings
- Dictionaries
- Sets
- File objects

A list is iterable, but it is not itself an iterator.

## 7.2 The Iterator Protocol

The iterator protocol uses two methods:

- `__iter__()` returns an iterator object.
- `__next__()` returns the next item. When there are no more items, it raises `StopIteration`.

Python's built-in `iter()` function obtains an iterator from an iterable. The built-in `next()` function requests the next value from an iterator.

Example:

```python
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
```

Output:

```text
10
20
30
```

The next call raises `StopIteration` because there are no more items.

You can demonstrate this safely:

```python
numbers = [10, 20, 30]
iterator = iter(numbers)

while True:
    try:
        value = next(iterator)
        print(value)
    except StopIteration:
        break
```

A `for` loop handles the iterator protocol automatically. You usually do not need to call `next()` yourself when using a normal `for` loop.

## 7.3 A Custom Iterator

You can create your own iterator by defining `__iter__()` and `__next__()`.

Example: a countdown iterator.

```python
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 0:
            raise StopIteration

        value = self.current
        self.current -= 1
        return value


for number in Countdown(3):
    print(number)
```

Output:

```text
3
2
1
0
```

Explanation:

1. `Countdown(3)` creates an iterator object.
2. `__iter__()` returns the iterator itself.
3. Each call to `__next__()` returns the current number.
4. The internal counter decreases.
5. When the counter goes below zero, `StopIteration` tells Python that the iterator is exhausted.

**Remember:** This iterator instance keeps its position. Once consumed, it is exhausted. Creating a new `Countdown(3)` creates a fresh iterator.

## 7.4 Why Iterators Are Useful

Iterators allow a program to process values one at a time instead of requiring all values to be stored in memory at once.

They are useful when:

- Processing large files.
- Reading records from a data source.
- Processing API results page by page.
- Working with streams of information.
- Building pipelines that transform data progressively.

## 7.5 Practice Questions

1. What is the difference between an iterable and an iterator?
2. What does `iter()` do?
3. What does `next()` do?
4. Which exception signals that an iterator has no more values?
5. Why is a list iterable but not itself an iterator?
6. Create an iterator that produces numbers from `1` to `5`.
7. What happens when you try to consume an exhausted iterator again?

---

# 8. Generators, `yield`, and Lazy Evaluation

## 8.1 What Is a Generator?

A generator is a convenient way to create an iterator using a function that contains the `yield` keyword.

A normal function typically returns a result and finishes. A generator function produces a value, pauses, and can continue later.

Example:

```python
def numbers():
    yield 10
    yield 20
    yield 30


for number in numbers():
    print(number)
```

Output:

```text
10
20
30
```

Calling `numbers()` creates a generator object. Its body starts running when a value is requested.

## 8.2 `return` Versus `yield`

- `return` sends a result back and ends the function.
- `yield` produces a value and pauses the function.
- When another value is requested, execution continues from the paused position.
- Local variables and the execution position are preserved between yields.

Example:

```python
def demo():
    print("Step 1")
    yield 100

    print("Step 2")
    yield 200


gen = demo()

print(next(gen))
print(next(gen))
```

Output:

```text
Step 1
100
Step 2
200
```

The first `next()` starts the generator and runs until the first `yield`.

The second `next()` resumes execution after the first `yield` and runs until the next one.

## 8.3 Lazy Evaluation

Lazy evaluation means that a value is produced only when it is requested, rather than calculating every value immediately.

Example:

```python
squares = (number * number for number in range(1_000_000))

print(next(squares))
print(next(squares))
```

Output:

```text
0
1
```

This generator expression does not create a million-item list. It calculates each value as it is requested.

## 8.4 Why Generators Can Save Memory

A list comprehension creates and stores all results:

```python
values = [number * number for number in range(1_000_000)]
```

A generator expression produces values progressively:

```python
values = (number * number for number in range(1_000_000))
```

Generators can reduce memory usage when processing large inputs.

They are not automatically faster in every situation. Use a list when you need to:

- Keep all results in memory.
- Access results by index.
- Iterate over the complete result repeatedly.
- Reuse the same collection several times.

Use a generator when values can be processed one at a time and storing the complete result is unnecessary.

## 8.5 Generator Pipelines

A generator pipeline chains stages together. Each stage produces values for the next stage without building every intermediate list.

Example:

```python
def read_numbers():
    for value in range(1, 11):
        yield value


def keep_even(numbers):
    for number in numbers:
        if number % 2 == 0:
            yield number


def square(numbers):
    for number in numbers:
        yield number * number


pipeline = square(keep_even(read_numbers()))

for value in pipeline:
    print(value)
```

Output:

```text
4
16
36
64
100
```

How the pipeline works:

1. `read_numbers()` produces numbers from 1 to 10.
2. `keep_even()` receives those values and produces only even numbers.
3. `square()` receives the even numbers and produces their squares.
4. The `for` loop requests the final values one at a time.

Each stage processes values progressively.

## 8.6 Generator Exhaustion

A generator object is normally consumed once.

```python
def values():
    yield 1
    yield 2

gen = values()

print(list(gen))
print(list(gen))
```

Output:

```text
[1, 2]
[]
```

The first conversion consumes the generator. It has no values left for the second conversion.

Call the generator function again to create a fresh generator:

```python
print(list(values()))
print(list(values()))
```

Output:

```text
[1, 2]
[1, 2]
```

## 8.7 Practice Questions

1. What does `yield` do?
2. How is `yield` different from `return`?
3. What does lazy evaluation mean?
4. Why can a generator use less memory than a list?
5. Are generators always faster than lists?
6. Why does converting the same generator to a list twice produce an empty second list?
7. Build a generator that yields the names of three servers.
8. Create a pipeline that produces numbers from 1 to 20, keeps only multiples of 3, and then squares them.

---

# 9. Decorators

## 9.1 What Is a Decorator?

A decorator is a callable that takes a function or class and returns a function or class.

Decorators are commonly used to add reusable behaviour without changing the original function's main code.

Common uses include:

- Logging.
- Measuring execution time.
- Caching.
- Authentication and authorisation checks.
- Retry behaviour.

## 9.2 Functions Are Objects

Functions are objects in Python. They can be assigned to variables and passed as arguments.

```python
def greet():
    print("Hello")

another_name = greet

another_name()
```

Output:

```text
Hello
```

`another_name` refers to the same function as `greet`.

This ability allows one function to receive another function as an argument.

## 9.3 A Basic Decorator

```python
from functools import wraps


def announce(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Before")

        result = func(*args, **kwargs)

        print("After")
        return result

    return wrapper


@announce
def greet(name):
    print(f"Hello, {name}")


greet("Alex")
```

Output:

```text
Before
Hello, Alex
After
```

Explanation:

- `announce` receives the original function.
- `wrapper` adds behaviour before and after calling it.
- `func(*args, **kwargs)` passes through the original arguments.
- `return result` preserves the original function's return value.
- `@announce` applies the decorator to `greet`.

The following syntax:

```python
@announce
def greet(name):
    print(f"Hello, {name}")
```

is shorthand for:

```python
def greet(name):
    print(f"Hello, {name}")

greet = announce(greet)
```

## 9.4 Why Use `functools.wraps`?

`@wraps(func)` preserves metadata from the original function, including its name and documentation string.

Without it, the decorated function may appear to have the wrapper's name and documentation.

Using `wraps` makes decorated functions easier to inspect and debug.

## 9.5 A Decorator with Arguments

A decorator with configuration uses an outer function to receive the configuration.

Example:

```python
from functools import wraps


def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None

            for _ in range(times):
                result = func(*args, **kwargs)

            return result

        return wrapper

    return decorator


@repeat(3)
def greet(name):
    print(f"Hello, {name}")


greet("Alex")
```

Output:

```text
Hello, Alex
Hello, Alex
Hello, Alex
```

There are three layers:

1. `repeat(3)` receives the decorator setting.
2. `decorator(func)` receives the function.
3. `wrapper(*args, **kwargs)` runs when the decorated function is called.

This example returns the result from the final execution of the wrapped function. It repeats the function three times, so use this pattern only when repeating the operation is safe.

## 9.6 Class-Based Decorators

A class can act as a decorator by implementing `__init__()` and `__call__()`.

- `__init__()` stores the function.
- `__call__()` makes the decorator instance callable.

Example:

```python
from functools import update_wrapper


class CountCalls:
    def __init__(self, func):
        self.func = func
        self.calls = 0
        update_wrapper(self, func)

    def __call__(self, *args, **kwargs):
        self.calls += 1
        print(f"Call number: {self.calls}")

        return self.func(*args, **kwargs)


@CountCalls
def greet(name):
    print(f"Hello, {name}")


greet("Alex")
greet("Riya")
```

Output:

```text
Call number: 1
Hello, Alex
Call number: 2
Hello, Riya
```

`update_wrapper()` copies useful metadata from the original function to the decorator object.

This simple class-based decorator is suitable for ordinary functions. Decorating methods can require extra care because of Python's descriptor behaviour.

## 9.7 Practical DevOps Example: Logging Function Calls

```python
from functools import wraps


def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Starting: {func.__name__}")

        result = func(*args, **kwargs)

        print(f"Finished: {func.__name__}")
        return result

    return wrapper


@log_execution
def check_server(server_name):
    print(f"Checking server: {server_name}")
    return "OK"


status = check_server("web-01")
print("Result:", status)
```

Output:

```text
Starting: check_server
Checking server: web-01
Finished: check_server
Result: OK
```

This example logs function execution to the terminal. Real applications may use Python's `logging` module to write structured logs.

## 9.8 Practice Questions

1. What does a decorator receive and return?
2. Why are functions described as objects in Python?
3. What is the purpose of the `wrapper` function?
4. What does `@wraps(func)` preserve?
5. What are the three layers of a decorator with arguments?
6. What makes a class instance callable?
7. Write a decorator that prints a message before calling a function.
8. Write a decorator that counts how many times a function is called.

---

# 10. Context Managers

## 10.1 What Is a Context Manager?

A context manager handles setup and cleanup around a block of code.

The most common syntax is `with`.

Example:

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Hello")
```

The file is closed when the `with` block exits, including when an exception occurs.

This is safer than opening a file and relying on the program to remember to close it.

Context managers are useful for managing resources such as:

- Files.
- Locks.
- Database connections.
- Temporary resources.
- Other objects that require cleanup.

## 10.2 `__enter__()` and `__exit__()`

A class can implement the context manager protocol using two special methods:

- `__enter__()` runs when entering the `with` block and returns the value assigned after `as`.
- `__exit__()` runs when leaving the block, including when an exception occurs.

Example:

```python
class ManagedResource:
    def __enter__(self):
        print("Setup")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Cleanup")
        return False


with ManagedResource() as resource:
    print("Working")
```

Output:

```text
Setup
Working
Cleanup
```

The arguments passed to `__exit__()` provide exception information:

- `exc_type`: the exception type, if an exception occurred.
- `exc_value`: the exception object, if an exception occurred.
- `traceback`: traceback information, if an exception occurred.

Returning `False` or `None` allows an exception to propagate. Returning `True` suppresses the exception.

Suppress an exception only when that is an intentional part of the context manager's design.

## 10.3 Generator-Based Context Managers with `contextlib`

The `contextlib.contextmanager` decorator allows you to create a context manager using a generator function.

The `yield` statement separates setup from the block being managed and cleanup.

```python
from contextlib import contextmanager


@contextmanager
def managed_resource():
    print("Setup")

    try:
        yield "Ready"
    finally:
        print("Cleanup")


with managed_resource() as resource:
    print(resource)
```

Output:

```text
Setup
Ready
Cleanup
```

The `finally` block makes cleanup run when the managed block exits, including when an exception occurs.

## 10.4 A Practical Example: Temporary Working Message

```python
from contextlib import contextmanager


@contextmanager
def deployment_step(name):
    print(f"Starting: {name}")

    try:
        yield
    finally:
        print(f"Finished: {name}")


with deployment_step("Configuration check"):
    print("Validating configuration...")
```

Output:

```text
Starting: Configuration check
Validating configuration...
Finished: Configuration check
```

This demonstrates the structure of a managed operation. It does not perform a real deployment.

## 10.5 Practice Questions

1. What problem does a context manager solve?
2. What does `__enter__()` do?
3. When is `__exit__()` called?
4. What do the exception arguments passed to `__exit__()` represent?
5. What is the purpose of `@contextmanager`?
6. Why is `finally` useful in a generator-based context manager?
7. Create a context manager that prints a start message and a cleanup message.

---

# 11. Advanced Exception Handling

## 11.1 What Are Exceptions?

Exceptions represent errors or unusual conditions during program execution.

They allow a program to report that an operation could not complete as expected.

Examples include:

- `ValueError`
- `TypeError`
- `FileNotFoundError`
- `KeyError`
- `PermissionError`
- `ZeroDivisionError`

An exception that is not handled may stop normal execution and display a traceback.

## 11.2 `try`, `except`, `else`, and `finally`

```python
try:
    number = int("42")

except ValueError:
    print("The input was not a valid integer.")

else:
    print("Conversion succeeded:", number)

finally:
    print("This block runs during exit.")
```

The blocks have different purposes:

| Block | Purpose |
|---|---|
| `try` | Contains code that may raise an exception |
| `except` | Handles a matching exception |
| `else` | Runs only if the `try` block completes without an exception |
| `finally` | Runs when leaving the `try` statement, whether an exception occurred or not |

Catch specific exceptions where possible. Avoid a bare `except:` because it can hide unexpected problems.

## 11.3 Raising an Exception with `raise`

Use `raise` when a function cannot safely continue with the supplied input or current state.

Example:

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount


print(withdraw(100, 30))
```

Output:

```text
70
```

If the amount is zero, negative, or greater than the balance, the function raises a `ValueError`.

The caller can decide how to handle that exception.

```python
try:
    remaining = withdraw(100, 150)

except ValueError as error:
    print("Withdrawal failed:", error)
```

Output:

```text
Withdrawal failed: Insufficient balance
```

## 11.4 Custom Exceptions

Custom exceptions allow an application to describe its own error conditions clearly.

Create a custom exception by defining a class that inherits from `Exception`.

```python
class InsufficientBalanceError(Exception):
    pass


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError("Not enough balance")

    return balance - amount


try:
    print(withdraw(100, 150))

except InsufficientBalanceError as error:
    print("Transaction failed:", error)
```

Output:

```text
Transaction failed: Not enough balance
```

For a real application, custom exception names should describe the problem. Callers should handle them at an appropriate boundary in the application.

## 11.5 Exception Chaining: `raise ... from ...`

Sometimes a low-level exception needs to be translated into a more meaningful application-level exception.

Exception chaining preserves the original cause.

```python
class ConfigurationError(Exception):
    pass


def load_port():
    try:
        return int("not-a-port")

    except ValueError as exc:
        raise ConfigurationError(
            "Port configuration must be an integer"
        ) from exc


load_port()
```

The `from exc` part explicitly sets the original exception as the cause.

The traceback can then show both:

1. The original `ValueError`.
2. The higher-level `ConfigurationError` that explains what the failure means to the application.

This is useful when a lower-level failure needs to be reported in the language of the application.

## 11.6 EAFP Versus LBYL

Python programmers commonly use two approaches when dealing with operations that may fail.

### EAFP: Easier to Ask Forgiveness than Permission

EAFP means trying the operation and handling the expected exception if it fails.

```python
data = {"name": "Alex"}

try:
    name = data["name"]

except KeyError:
    name = "Unknown"

print(name)
```

Output:

```text
Alex
```

The code attempts to read the key. If the key is missing, it handles `KeyError`.

### LBYL: Look Before You Leap

LBYL means checking whether an operation appears safe before performing it.

```python
data = {"name": "Alex"}

if "name" in data:
    name = data["name"]
else:
    name = "Unknown"

print(name)
```

Output:

```text
Alex
```

The code checks whether the key exists before reading it.

### EAFP and LBYL comparison

| Style | Approach |
|---|---|
| EAFP | Try the operation and handle a specific exception |
| LBYL | Check first, then perform the operation |

In Python, EAFP is often natural when the operation itself is the best test.

LBYL can be appropriate when checking is cheap and clear.

Be aware that a check followed by an operation can have a **race condition** when shared state changes between the check and the operation. For example, a file might exist when checked but be removed before it is opened.

## 11.7 Good Exception-Handling Practices

- Catch specific exceptions whenever possible.
- Keep the `try` block focused on the operation that may fail.
- Do not silently ignore errors.
- Display or log useful context.
- Use custom exceptions when they make application errors clearer.
- Preserve the original cause when translating exceptions.
- Use `finally` or a context manager for cleanup.
- Do not use exceptions as a replacement for ordinary conditions when a simple condition is clearer.

## 11.8 Practice Questions

1. What is the purpose of `raise`?
2. Why might an application define a custom exception?
3. What does `raise NewError(...) from exc` do?
4. What is the difference between EAFP and LBYL?
5. Why can an empty `except:` block be dangerous?
6. Write a function that raises `ValueError` when a supplied port number is outside the range 1 to 65535.
7. Create a custom `ConfigurationError` exception and use it when a required configuration value is missing.
8. Explain why a check followed by an operation can sometimes have a race condition.

---

# 12. Advanced DevOps Practice: Process a Service Inventory

This exercise combines several concepts from this part.

## Scenario

A small automation script receives service information. It needs to:

1. Process service records one at a time.
2. Ignore services that are not enabled.
3. Convert each enabled service's CPU value into a health label.
4. Handle invalid CPU values.
5. Log the start and end of the report operation.
6. Avoid creating unnecessary intermediate lists.

## Starter Data

```python
services = [
    {"name": "nginx", "cpu": "35", "enabled": True},
    {"name": "mysql", "cpu": "82", "enabled": True},
    {"name": "redis", "cpu": "not-available", "enabled": True},
    {"name": "backup", "cpu": "10", "enabled": False}
]
```

## Suggested Requirements

### Step 1: Create a generator

Write a generator called `enabled_services()` that receives the service records and yields only enabled services.

### Step 2: Create a function

Write a function called `get_health_status(cpu_usage)` that:

- Returns `"OK"` when CPU usage is below 70.
- Returns `"WARNING"` when CPU usage is from 70 up to, but not including, 90.
- Returns `"CRITICAL"` when CPU usage is 90 or higher.

### Step 3: Handle invalid values

Convert the CPU value to a number. If conversion fails, handle `ValueError` and report that the value is invalid.

### Step 4: Use a decorator

Create a simple decorator that prints a message before and after the report function runs.

### Step 5: Use a context manager

Create a context manager that prints when report generation starts and when cleanup is complete.

### Step 6: Print the report

The report should display each enabled service and its health status.

The invalid CPU value for Redis should not crash the entire report.

## Expected Report Shape

The exact wording may differ, but the report should communicate results similar to:

```text
nginx: 35% - OK
mysql: 82% - WARNING
redis: invalid CPU value
```

The backup service should not appear because it is disabled.

**Challenge:** Try to complete the exercise without creating an additional list of enabled services. Use the generator to process records progressively.

---

# 13. Final Review and Readiness Checklist

You are ready to move forward when you can explain or demonstrate the following:

## Objects and References

- [ ] Explain that variables refer to objects.
- [ ] Describe object identity, type, and value.
- [ ] Explain mutable and immutable objects.
- [ ] Distinguish `is` from `==`.
- [ ] Explain shallow copy versus deep copy.

## Advanced Functions

- [ ] Explain why mutable default arguments can cause unexpected behaviour.
- [ ] Use `None` as a safe default for optional mutable collections.
- [ ] Explain `*args` and `**kwargs`.
- [ ] Unpack lists and dictionaries into function calls.
- [ ] Create keyword-only parameters.

## Scope and Closures

- [ ] Explain the LEGB rule.
- [ ] Distinguish local, enclosing, global, and built-in scope.
- [ ] Use `global` and `nonlocal` appropriately.
- [ ] Explain what a closure remembers.
- [ ] Recognise the late-binding behaviour of lambdas in loops.

## Comprehensions and Collections

- [ ] Write list, dictionary, and set comprehensions.
- [ ] Create a generator expression.
- [ ] Choose between lists, tuples, sets, and dictionaries.
- [ ] Explain typical collection operation complexity.
- [ ] Recognise when `deque`, `Counter`, and `defaultdict` are useful.

## Iterators and Generators

- [ ] Explain iterable versus iterator.
- [ ] Describe `__iter__()` and `__next__()`.
- [ ] Explain `StopIteration`.
- [ ] Create a simple custom iterator.
- [ ] Create a generator using `yield`.
- [ ] Explain lazy evaluation and generator exhaustion.
- [ ] Build a simple generator pipeline.

## Decorators and Context Managers

- [ ] Explain what a decorator does.
- [ ] Write a basic function decorator.
- [ ] Explain why `functools.wraps` is useful.
- [ ] Understand decorators with arguments.
- [ ] Recognise a class-based decorator.
- [ ] Explain the purpose of a context manager.
- [ ] Understand `__enter__()` and `__exit__()`.
- [ ] Create a generator-based context manager.

## Advanced Exceptions

- [ ] Raise an exception using `raise`.
- [ ] Define a custom exception.
- [ ] Explain exception chaining.
- [ ] Distinguish EAFP and LBYL.
- [ ] Handle expected errors without hiding unexpected failures.

---

## Key Takeaway

Advanced Python is not about using the most complicated syntax. It is about understanding how Python manages objects, values, functions, iteration, resources, and errors.

These concepts help you build automation code that is easier to maintain, more memory-aware, and more reliable when working with real systems.
