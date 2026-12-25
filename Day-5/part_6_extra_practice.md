# Part 5: Extra Practice

Try these tasks without copying the example solutions.

## Exercise 1: Application JSON

Create a JSON file describing an application. Include:
- Application name.
- Environment.
- Number of replicas.
- Whether the application is enabled.
- A list of server names.

Write a Python script that reads the file and prints each value.

Hint: Use `json.load()` and dictionary keys.

## Exercise 2: Write JSON

Create a Python dictionary containing application settings. Write it into `application_config.json` using `json.dump()` and `indent=4`. Open the file and check that the content is readable.

## Exercise 3: Nested JSON

Create a JSON file containing an application name, a nested `database` object with `host` and `port`, and a `servers` list containing three server names. Read it and print the application name, database host, database port and second server.

## Exercise 4: YAML configuration

Create a YAML file containing an application name, an environment, a nested database object and a list of server names. Read it using `yaml.safe_load()` and print the application name and first server.

## Exercise 5: Find error codes

Given:

```text
ERROR code 404
WARNING code 301
ERROR code 503
INFO code 200
```

Use `re.findall()` to find all three-digit numbers.

Hint: Use `r"\d{3}"`.

## Exercise 6: Extract dates

Given:

```text
Backup completed on 2026-12-17
Deployment started on 2026-12-18
Application checked on 2026-12-19
```

Use regex to extract all dates in `YYYY-MM-DD` format.

Hint: Use `r"\d{4}-\d{2}-\d{2}"`.

## Exercise 7: Replace numbers

Given:

```text
User 1042 logged in. User 2048 logged out.
```

Use `re.sub()` to replace every number with `USER_ID`.

Expected result:

```text
User USER_ID logged in. User USER_ID logged out.
```

Hint: Use `r"\d+"`.

---

# Module 5 Recap

In this module, you learned:

- JSON is a common format for storing and exchanging structured data.
- JSON supports objects, arrays, strings, numbers, booleans and `null`.
- Python's built-in `json` module reads and writes JSON.
- `json.load()` reads from a file, while `json.loads()` reads from a string.
- `json.dump()` writes to a file, while `json.dumps()` creates a JSON string.
- Nested values can be accessed through dictionary keys and list indexes.
- Invalid JSON can raise `json.JSONDecodeError`.
- YAML is a human-friendly format commonly used for configuration.
- YAML uses indentation to represent nested structures.
- YAML lists use hyphen-prefixed items.
- PyYAML can be installed with `python -m pip install pyyaml`.
- `yaml.safe_load()` reads YAML into Python objects.
- `yaml.safe_dump()` writes Python objects as YAML.
- `safe_load()` is preferred when loading untrusted YAML.
- Regex is a pattern used to find matching text.
- `\d` matches digits, `\w` matches word characters and `\s` matches whitespace.
- `re.search()` finds the first match.
- `re.findall()` finds all matches.
- `re.sub()` replaces matching text.
- Regex patterns should be kept simple and tested.

## Final readiness checklist

You are ready to move to the next module when you can do the following without copying the examples:

- [ ] Explain what JSON is used for.
- [ ] Identify JSON objects, arrays, strings, numbers, booleans and null values.
- [ ] Read JSON from a file using `json.load()`.
- [ ] Read JSON text using `json.loads()`.
- [ ] Write JSON to a file using `json.dump()`.
- [ ] Convert Python data into JSON text using `json.dumps()`.
- [ ] Access nested JSON values.
- [ ] Handle invalid JSON.
- [ ] Explain what YAML is used for.
- [ ] Understand YAML key-value pairs, indentation, nested values and lists.
- [ ] Install PyYAML.
- [ ] Read YAML using `yaml.safe_load()`.
- [ ] Write YAML using `yaml.safe_dump()`.
- [ ] Explain why `safe_load()` is preferred for untrusted YAML.
- [ ] Explain what a regular expression does.
- [ ] Use `\d`, `\w` and `\s` in simple patterns.
- [ ] Use `re.search()` to find a match.
- [ ] Use `re.findall()` to collect multiple matches.
- [ ] Use `re.sub()` to replace matching text.
- [ ] Extract simple dates or error codes from sample logs.
- [ ] Explain why regex patterns should be tested and kept readable.

**Next module:** APIs and HTTP Requests.
