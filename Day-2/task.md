## Final Mini Project: Server Health Report

Build a small Python program that combines the concepts from Day 2.

Your program should:

1. Store several servers and their CPU usage in a dictionary.
2. Create a function that receives CPU usage and returns `OK`, `WARNING`, or `CRITICAL`.
3. Use a loop to process every server.
4. Use conditions to decide each server's status.
5. Use `try` and `except` to handle an invalid CPU usage value.
6. Print a readable health report.

Example starting data:

```python
servers = {
    "web-01": 65,
    "web-02": 82,
    "db-01": 95
}
```

Expected output:

```text
web-01: 65% - OK
web-02: 82% - WARNING
db-01: 95% - CRITICAL
```

The goal is to understand how the concepts work together. Try to write the program independently before looking for a complete solution.