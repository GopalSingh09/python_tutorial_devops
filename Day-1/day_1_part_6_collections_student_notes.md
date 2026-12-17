# Day 1 – Part 6: Python Collections

## 1. What Are Collections?

A collection stores multiple values together in one variable.

In DevOps, scripts often work with several server names, application settings, cloud resources, installed tools, or configuration values. Collections help organise and manage this information.

Python has four commonly used collection types:

1. **List**
2. **Tuple**
3. **Dictionary**
4. **Set**

Python also provides **frozenset**, which is an immutable version of a set.

Each collection has different properties. The most important ones are:

- **Ordered:** Whether the collection maintains a defined order.
- **Mutable:** Whether you can change the collection after creating it.
- **Duplicates:** Whether repeated values are allowed.
- **Indexing:** Whether you can access an item using its position.

---

## 2. List

A list stores multiple values in a specific order. Lists are mutable, so you can add, remove, or update items after creating one.

Lists use square brackets: `[]`.

```python
servers = ["web-01", "web-02", "db-01"]

print(servers)
```

Output:

```text
['web-01', 'web-02', 'db-01']
```

### 2.1 Access an item

List positions are called indexes. Python indexing starts at `0`.

```python
print(servers[0])
print(servers[1])
print(servers[2])
```

Output:

```text
web-01
web-02
db-01
```

- Index `0` means the first item.
- Index `1` means the second item.
- Index `2` means the third item.

You can also use a negative index to access items from the end:

```python
print(servers[-1])
```

Output:

```text
db-01
```

### 2.2 Change an item

Because lists are mutable, you can update an item by assigning a new value to its index.

```python
servers[1] = "web-03"

print(servers)
```

Output:

```text
['web-01', 'web-03', 'db-01']
```

### 2.3 Add an item

Use `append()` to add an item to the end of a list.

```python
servers.append("cache-01")

print(servers)
```

Output:

```text
['web-01', 'web-03', 'db-01', 'cache-01']
```

### 2.4 Remove an item

Use `remove()` to remove the first matching value.

```python
servers.remove("db-01")

print(servers)
```

Output:

```text
['web-01', 'web-03', 'cache-01']
```

### 2.5 Lists allow duplicate values

A list can contain the same value more than once.

```python
environments = ["dev", "production", "dev"]

print(environments)
```

Output:

```text
['dev', 'production', 'dev']
```

### When should you use a list?

Use a list when you need an ordered group of values that may need to be added, removed, or updated.

**DevOps example:** A list of server names that a monitoring script must check.

---

## 3. Tuple

A tuple stores multiple values in a specific order. Unlike a list, a tuple is immutable. Once created, its individual items cannot be reassigned, added, or removed.

Tuples usually use round brackets: `()`.

```python
regions = ("ap-south-1", "us-east-1", "eu-west-1")

print(regions)
```

Output:

```text
('ap-south-1', 'us-east-1', 'eu-west-1')
```

### 3.1 Access an item

Tuples support indexing, just like lists.

```python
print(regions[0])
print(regions[-1])
```

Output:

```text
ap-south-1
eu-west-1
```

### 3.2 Tuples cannot be changed

The following assignment is not allowed:

```python
regions[0] = "ap-south-2"
```

It raises a `TypeError` because tuple items cannot be reassigned.

You can still create a new tuple using values from an existing tuple, but you cannot modify the original tuple in place.

### 3.3 Tuples allow duplicate values

```python
ports = (80, 443, 80)

print(ports)
```

Output:

```text
(80, 443, 80)
```

### 3.4 Creating a tuple with one item

A single value inside parentheses is not automatically a tuple. Include a trailing comma:

```python
single_region = ("ap-south-1",)

print(type(single_region))
```

Output:

```text
<class 'tuple'>
```

### When should you use a tuple?

Use a tuple for an ordered group of values that should remain fixed.

**DevOps example:** A fixed collection of supported deployment regions or constant configuration values.

---

## 4. Dictionary

A dictionary stores information as **key-value pairs**. Each key identifies its associated value.

Dictionaries use curly brackets: `{}`.

```python
server = {
    "name": "web-01",
    "environment": "production",
    "status": "running",
    "cpu_usage": 65
}
```

Think of this as a small record about one server.

- `"name"` is a key.
- `"web-01"` is the value associated with that key.
- `"environment"` is another key.
- `"production"` is its value.

### 4.1 Access a value using its key

```python
print(server["name"])
print(server["status"])
```

Output:

```text
web-01
running
```

Dictionaries are accessed using keys, not numeric indexes.

### 4.2 Update a value

Assign a new value to an existing key.

```python
server["cpu_usage"] = 75

print(server["cpu_usage"])
```

Output:

```text
75
```

### 4.3 Add a new key-value pair

Assign a value to a key that does not exist yet.

```python
server["region"] = "ap-south-1"

print(server["region"])
```

Output:

```text
ap-south-1
```

### 4.4 Use `get()`

If you try to access a key that does not exist with square brackets, Python raises a `KeyError`.

```python
print(server["owner"])
```

If `"owner"` is not present, this raises an error.

Use `get()` when a key might be missing:

```python
print(server.get("name"))
print(server.get("owner", "Not assigned"))
```

Output:

```text
web-01
Not assigned
```

`get()` returns the value if the key exists. Otherwise, it returns `None` by default, or the default value you provide.

### 4.5 Dictionary keys must be unique

A dictionary cannot keep two separate values under the same key. If a key is repeated, the later value replaces the earlier value.

```python
server = {
    "status": "starting",
    "status": "running"
}

print(server)
```

Output:

```text
{'status': 'running'}
```

Dictionary values can be repeated, but keys must be unique.

### 4.6 Dictionaries maintain insertion order

Modern Python dictionaries preserve the order in which keys are inserted.

```python
server = {
    "name": "web-01",
    "status": "running",
    "region": "ap-south-1"
}

print(list(server))
```

Output:

```text
['name', 'status', 'region']
```

### When should you use a dictionary?

Use a dictionary when information has labels or named fields.

Dictionaries are common in DevOps for:

- Application configuration.
- Server details.
- API responses.
- Cloud resource information.
- Environment settings.

You will use dictionaries again when learning JSON, APIs, and AWS automation.

---

## 5. Set

A set stores unique values. If the same value appears more than once when a set is created, only one copy is kept.

Sets use curly brackets: `{}`.

```python
environments = {"dev", "staging", "production", "dev"}

print(environments)
```

The value `"dev"` appears only once.

The output order may differ because sets do not guarantee a display order.

### 5.1 Sets contain unique values

```python
ports = {80, 443, 80, 8080, 443}

print(ports)
```

The set contains only the unique values `80`, `443`, and `8080`.

### 5.2 Sets are unordered

A set does not maintain items in a defined positional order. Therefore, you cannot access set items using indexes.

This is not supported:

```python
# print(environments[0])
```

Do not rely on the order in which set items are displayed.

### 5.3 Sets are mutable

You can add and remove values after creating a set.

Use `add()` to add one item:

```python
installed_tools = {"python", "git"}

installed_tools.add("docker")

print(installed_tools)
```

Use `remove()` to remove an item:

```python
installed_tools.remove("git")

print(installed_tools)
```

`remove()` raises a `KeyError` if the value is not present. Use `discard()` if you want to remove a value without an error when it is missing:

```python
installed_tools.discard("terraform")
```

### 5.4 Set operations

Sets are useful when comparing groups of unique values.

**Difference (`-`)**

Find values that are in one set but not in another:

```python
required_tools = {"python", "git", "docker"}
installed_tools = {"python", "docker"}

missing_tools = required_tools - installed_tools

print(missing_tools)
```

Output:

```text
{'git'}
```

**Union (`|`)**

Combine the unique values from both sets:

```python
team_a = {"python", "git"}
team_b = {"docker", "git"}

print(team_a | team_b)
```

Result: a set containing `"python"`, `"git"`, and `"docker"`.

**Intersection (`&`)**

Find values that appear in both sets:

```python
team_a = {"python", "git"}
team_b = {"docker", "git"}

print(team_a & team_b)
```

Output:

```text
{'git'}
```

### When should you use a set?

Use a set when you need unique values or need to compare groups of values.

**DevOps example:** Finding missing tools, comparing installed packages, or identifying unique environment names.

---

## 6. Frozenset

A `frozenset` is an immutable version of a set.

Like a normal set:

- It stores unique values.
- It does not guarantee a positional order.
- It does not support indexing.

Unlike a normal set:

- It cannot be changed after creation.
- You cannot add or remove items.

Create a frozenset using `frozenset()`:

```python
allowed_regions = frozenset(["ap-south-1", "us-east-1", "eu-west-1"])

print(allowed_regions)
```

The displayed order may vary.

### 6.1 Frozensets contain unique values

```python
allowed_ports = frozenset([80, 443, 80, 8080])

print(allowed_ports)
```

The value `80` is stored only once.

### 6.2 Frozensets cannot be modified

These operations are not supported:

```python
# allowed_regions.add("eu-west-1")
# allowed_regions.remove("us-east-1")
```

They would raise an `AttributeError` because a frozenset has no methods for adding or removing items.

### 6.3 Frozensets support set comparisons

A frozenset can still be used in set operations such as union, intersection, and difference.

```python
required_tools = frozenset(["python", "git", "docker"])
installed_tools = {"python", "docker"}

missing_tools = required_tools - installed_tools

print(missing_tools)
```

Output:

```text
{'git'}
```

These operations return a new set-like result. They do not modify the original frozenset.

### When should you use a frozenset?

Use a frozenset when you need unique values that must not be changed.

**DevOps example:** A fixed set of allowed environment names, supported regions, or permitted configuration options.

---

## 7. Collection Properties at a Glance

The following table compares the main properties of each collection.

| Collection | Ordered? | Mutable? | Allows duplicates? | Supports indexing? |
|---|---|---|---|---|
| List | Yes | Yes | Yes | Yes |
| Tuple | Yes | No | Yes | Yes |
| Dictionary | Yes, preserves insertion order | Yes | Keys: No; values: Yes | No positional indexing; access by key |
| Set | No | Yes | No | No |
| Frozenset | No | No | No | No |

### What do these properties mean?

**Ordered**

The collection maintains a defined order. For lists and tuples, this means items have positions. Dictionaries preserve the order in which keys are inserted. Sets and frozensets do not promise a positional order.

**Mutable**

The collection can be changed after it is created. Lists, dictionaries, and sets are mutable. Tuples and frozensets are immutable.

**Duplicates**

A collection allows duplicates if the same value can appear more than once. Lists and tuples allow duplicate items. Sets and frozensets keep only unique values. Dictionary keys must be unique, but dictionary values can repeat.

**Indexing**

Indexing means accessing an item by its numeric position, such as `servers[0]`. Lists and tuples support indexing. Dictionaries use keys, while sets and frozensets do not support indexing.

---

## 8. Important Syntax Differences

Curly brackets `{}` are used for both dictionaries and sets, but their contents determine the type.

```python
# Dictionary: key-value pairs
server = {"name": "web-01"}

# Set: individual unique values
regions = {"ap-south-1", "us-east-1"}

# Empty dictionary
empty_dictionary = {}

# Empty set
empty_set = set()

# Empty frozenset
empty_frozenset = frozenset()
```

Check the types:

```python
print(type(server))
print(type(regions))
print(type(empty_dictionary))
print(type(empty_set))
print(type(empty_frozenset))
```

Output:

```text
<class 'dict'>
<class 'set'>
<class 'dict'>
<class 'set'>
<class 'frozenset'>
```

Remember: `{}` creates an empty dictionary, not an empty set.

---

## 9. Choosing the Right Collection

Use these simple questions to help choose a collection:

- Do you need an ordered group that you can update? Use a **list**.
- Do you need an ordered group that should remain fixed? Use a **tuple**.
- Do you need labelled information stored as key-value pairs? Use a **dictionary**.
- Do you need unique values that you can update? Use a **set**.
- Do you need unique values that must remain fixed? Use a **frozenset**.

---

## 10. Practice Exercises

### Exercise 1: Server list

Create a list containing:

```text
web-01, web-02, db-01
```

Then:

1. Print the first server.
2. Change `web-02` to `web-03`.
3. Add `cache-01`.
4. Remove `db-01`.
5. Print the final list.

### Exercise 2: Fixed regions

Create a tuple containing three cloud region names.

1. Print the first region.
2. Print the last region.
3. Try to change one region and observe the error.

Why does Python prevent the change?

### Exercise 3: Server dictionary

Create a dictionary containing:

- `name`: `web-01`
- `environment`: `production`
- `status`: `running`
- `cpu_usage`: `65`

Then:

1. Print the server name.
2. Update CPU usage to `75`.
3. Add a `region` key with the value `ap-south-1`.
4. Use `get()` to retrieve an `owner` value with the default `"Not assigned"`.

### Exercise 4: Unique environments

Create a set containing:

```text
dev, staging, production, dev
```

Print the set.

How many unique values does it contain?

### Exercise 5: Find missing tools

Create two sets:

```python
required_tools = {"python", "git", "docker", "terraform"}
installed_tools = {"python", "docker"}
```

Use set difference to find the missing tools.

Expected result: a set containing `"git"` and `"terraform"`.

### Exercise 6: Fixed allowed regions

Create a frozenset containing three allowed region names.

1. Print the frozenset.
2. Check whether a region is present using `in`.
3. Try to add another region and observe the error.

Why is a frozenset different from a normal set?

---

## 11. Quick Recap

| Collection | Main idea | Example use |
|---|---|---|
| List | Ordered and changeable | Server names to process |
| Tuple | Ordered and fixed | Constant region values |
| Dictionary | Key-value information | Server configuration |
| Set | Unique and changeable values | Find missing tools |
| Frozenset | Unique and fixed values | Fixed allowed options |

## 12. Readiness Check

You are ready to move forward when you can:

- [ ] Create a list and access items using indexes.
- [ ] Add, update, and remove list items.
- [ ] Explain why a tuple cannot be modified.
- [ ] Create a dictionary and access values using keys.
- [ ] Explain why dictionary keys must be unique.
- [ ] Create a set and explain how it removes duplicates.
- [ ] Use set difference to find missing values.
- [ ] Explain how a frozenset differs from a normal set.
- [ ] Choose an appropriate collection for a simple DevOps task.

**Key takeaway:** Collections help organise groups of values. Choosing the right collection makes a Python script easier to understand and work with.
