# Part 3: Regular Expressions (Regex)

## 1. What is a regular expression?

A **regular expression**, also called **regex**, is a pattern used to find matching text. Regex can help find error codes, dates and IP-like strings in logs, replace text, or check a simple text format.

Python provides the built-in `re` module.

```python
# Import Python's built-in regular expression module.
import re
```

You do not need to install it.

## 2. Search for literal text

A literal pattern looks for the exact text you provide.

```python
# Import the regex module.
import re

# Store a sample application log line.
log_line = "2026-12-17 ERROR payment service unavailable"

# Search the log line for the exact text ERROR.
match = re.search(r"ERROR", log_line)

# Check whether the pattern was found.
if match:
    # Print this message when ERROR is present.
    print("An error was found.")
else:
    # Print this message when ERROR is not present.
    print("No error was found.")
```

Output:

```text
An error was found.
```

The `r` before the pattern creates a raw string. Raw strings are useful for regex because backslashes are common in patterns.

## 3. Useful regex symbols

| Pattern | Meaning | Example |
|---|---|---|
| `ERROR` | Exact text | `ERROR` |
| `\d` | One digit from 0 to 9 | `7` |
| `\w` | A word character: letters, digits or underscore | `server_01` |
| `\s` | Whitespace, such as a space or tab | A space |
| `.` | Any character except a newline by default | `a`, `7`, `!` |
| `+` | One or more repetitions of the previous pattern | `\d+` |
| `{3}` | Exactly three repetitions | `\d{3}` |
| `{1,3}` | From one to three repetitions | `\d{1,3}` |

Example:

```python
# Import the regex module.
import re

# Store a message containing a numeric error code.
message = "Service failed with error code 503"

# Search for the word code, a whitespace character and three digits.
match = re.search(r"code\s\d{3}", message)

# Print the matching text if it was found.
if match:
    print("Matched:", match.group())
```

Output:

```text
Matched: code 503
```

`match.group()` returns the text that matched the pattern.

## 4. Find one or more digits with \d+

The `+` symbol means one or more repetitions of the previous pattern. Therefore, `\d+` means one or more digits.

```python
# Import the regex module.
import re

# Store a message containing an error code.
message = "Payment service returned error 503"

# Find the first group of one or more digits.
match = re.search(r"\d+", message)

# Print the matched digits if a match was found.
if match:
    print("Error code:", match.group())
```

Output:

```text
Error code: 503
```

## 5. Find all matches using re.findall()

`re.search()` finds the first match. `re.findall()` returns all matching parts in a list.

```python
# Import the regex module.
import re

# Store a log line containing several numbers.
log_line = "web-01 handled 120 requests and web-02 handled 95 requests"

# Find every group of one or more digits.
numbers = re.findall(r"\d+", log_line)

# Print the list of matching number strings.
print(numbers)
```

Output:

```text
['01', '120', '02', '95']
```

The results are strings. Convert them with `int()` if you need to perform calculations.

## 6. Extract dates from text

A simple pattern for dates written as `YYYY-MM-DD` is:

```text
\d{4}-\d{2}-\d{2}
```

- `\d{4}` matches exactly four digits.
- `-` matches a hyphen.
- `\d{2}` matches exactly two digits.
- The final `\d{2}` matches the day.

```python
# Import the regex module.
import re

# Store sample log text containing two dates.
log_text = "2026-12-17 INFO Application started\n2026-12-18 ERROR Database failed"

# Find all text matching the YYYY-MM-DD pattern.
dates = re.findall(r"\d{4}-\d{2}-\d{2}", log_text)

# Print the list of matching date strings.
print(dates)
```

Output:

```text
['2026-12-17', '2026-12-18']
```

This pattern checks the shape of a date. It does not confirm that the date is a real calendar date.

## 7. Find IP-like strings

An IPv4 address is commonly written as four numbers separated by dots, for example `192.168.1.10`.

A simple pattern for four groups of one to three digits is:

```text
\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}
```

- `\d{1,3}` means one to three digits.
- `\.` means a literal dot. The backslash is needed because a plain dot has a special meaning in regex.

```python
# Import the regex module.
import re

# Store a sample log line containing an IP-like string.
log_line = "Connection received from 192.168.1.10"

# Find four groups of one to three digits separated by literal dots.
ip_like_values = re.findall(
    r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}",
    log_line
)

# Print the matching strings.
print(ip_like_values)
```

Output:

```text
['192.168.1.10']
```

**Important:** This is a learning pattern, not a complete IP address validator. It can also match invalid values such as `999.999.999.999`.

## 8. Replace text using re.sub()

Use `re.sub()` to replace matching text.

```python
# Import the regex module.
import re

# Store a sample log message.
log_line = "Server web-01 handled 120 requests"

# Replace each group of digits with the word NUMBER.
cleaned_line = re.sub(r"\d+", "NUMBER", log_line)

# Print the updated string.
print(cleaned_line)
```

Output:

```text
Server web-NUMBER handled NUMBER requests
```

`re.sub()` returns a new string. It does not change the original string.

## 9. Find ERROR lines in a log file

```python
# Import the regex module.
import re

# Open the application log file in read mode.
with open("application.log", "r", encoding="utf-8") as file:
    # Read the file one line at a time.
    for line in file:
        # Search the current line for the exact text ERROR.
        match = re.search(r"ERROR", line)

        # Check whether the pattern was found.
        if match:
            # Print the matching line without its ending newline.
            print(line.strip())
```

For a simple fixed word search, `"ERROR" in line` is also suitable. Regex becomes more useful when searching for patterns such as dates, numbers or codes.

## 10. Keep regex patterns simple

Regex can become difficult to read when patterns are very long.

- Start with a small pattern.
- Test it with several example strings.
- Use clear variable names.
- Add a comment explaining what the pattern should match.
- Do not use complicated regex when a simple string check is enough.

### Common regex mistakes

- Forgetting that `.` has a special meaning. Use `\.` for a literal dot.
- Forgetting that `\d+` can match multiple digits.
- Using `re.search()` when you need all matches. Use `re.findall()` for all matches.
- Assuming a date or IP-like match proves the value is valid.
- Writing a complicated pattern without testing it.
- Forgetting that `re.findall()` normally returns strings.

### Check your understanding

1. What is a regular expression?
2. What does `\d` match?
3. What does `\w` match?
4. What does `\s` match?
5. What is the difference between `re.search()` and `re.findall()`?
6. What does `re.sub()` do?
7. Why does the IP-like pattern use `\.`?
8. Why should regex patterns be tested?

---
