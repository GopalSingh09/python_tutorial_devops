    ## 9. Student practice

Complete these exercises in order. Use the public test API listed above. Do not use real API keys or personal credentials.

### Exercise 1: Make a GET request

1. Create a file named `get_post.py`.
2. Import the `requests` library.
3. Send a GET request to:

   `https://jsonplaceholder.typicode.com/posts/1`

4. Print the HTTP status code.
5. Convert the response to JSON.
6. Print the post's `title`.

**Expected skills:** `requests.get()`, `response.status_code`, and `response.json()`.

### Exercise 2: Add a timeout

1. Add `timeout=10` to the GET request.
2. Explain why a timeout is useful in an automation script.
3. Add a handler for `requests.exceptions.Timeout`.

### Exercise 3: Use query parameters

1. Send a GET request to:

   `https://jsonplaceholder.typicode.com/posts`

2. Pass `userId=1` using the `params` argument.
3. Convert the response to JSON.
4. Print the number of posts returned.
5. Print the title of each post.

### Exercise 4: Handle a failed request

1. Try requesting a deliberately incorrect endpoint, such as:

   `https://jsonplaceholder.typicode.com/unknown-resource`

2. Call `raise_for_status()`.
3. Handle the HTTP error.
4. Print a useful message rather than allowing an unexplained traceback to end the script.

The purpose is to learn how to recognize and handle an unsuccessful response.

### Exercise 5: Send JSON using POST

1. Send a POST request to:

   `https://jsonplaceholder.typicode.com/posts`

2. Send a Python dictionary using the `json` argument.
3. Include `title`, `body`, and `userId` fields.
4. Check the response status.
5. Print the returned JSON.

Remember: JSONPlaceholder simulates the creation of a post. It does not permanently store it.

### Exercise 6: Read a pretend token from an environment variable

1. Import `os`.
2. Read `PRACTICE_API_TOKEN` using `os.getenv()`.
3. Check whether the value exists.
4. Print a message saying whether a practice token is available.
5. Do not print the token value.
6. Use only the fake training value shown in this module.

---

## 10. Mini-project: API Health Checker

### Goal

Build a small Python script that checks whether an HTTP endpoint is responding.

This is a simple example of a task that can be useful in monitoring and deployment automation.

### Requirements

Create a file named `api_health_checker.py`.

Your script should:

1. Store an API URL in a variable.
2. Send a GET request with a timeout.
3. Print the status code when a response is received.
4. Treat a successful HTTP response as healthy.
5. Handle timeout and connection/request failures.
6. Avoid printing credentials or other secrets.

### Starter code

```python
import requests  # Import Requests so the script can check an HTTP endpoint.

url = "https://jsonplaceholder.typicode.com/posts/1"  # Set the endpoint that we want to check.

try:  # Begin handling possible network and HTTP errors.
    response = requests.get(url, timeout=10)  # Send a GET request with a 10-second timeout.
    print("HTTP status:", response.status_code)  # Display the status code returned by the server.
    response.raise_for_status()  # Raise an exception if the status is 4xx or 5xx.
    print("API health: HEALTHY")  # Report success only after the status check passes.
except requests.exceptions.Timeout:  # Handle a request that takes too long.
    print("API health: TIMEOUT")  # Report that the endpoint did not respond in time.
except requests.exceptions.RequestException as error:  # Handle other request or HTTP failures.
    print("API health: FAILED")  # Report that the check did not succeed.
    print("Reason:", error)  # Display diagnostic information without exposing credentials.
```

### Example output

A successful request may look like:

```text
HTTP status: 200
API health: HEALTHY
```

A failed request will produce a failure message. The exact error text depends on the problem.

### Extension tasks

When the basic version works, try these improvements:

- Move the URL into a command-line argument in a later module.
- Add the response time to the output.
- Check more than one endpoint.
- Write the result to a log file.
- Return a non-zero exit code when the health check fails. You will use this idea again when working with CLI scripts and CI/CD.

---

## 11. Common mistakes to avoid

| Mistake | Better approach |
|---|---|
| Forgetting to install Requests | Run `python -m pip install requests` in the correct Python environment |
| Sending a request without a timeout | Set a sensible timeout, such as `timeout=10` |
| Assuming every response is successful | Check the status code or call `raise_for_status()` |
| Assuming every response is JSON | Handle JSON decoding errors |
| Using `data=` when the API expects JSON | Use `json=` with a Python dictionary |
| Putting a real token in source code | Read it from an environment variable or an approved secret manager |
| Printing a token while debugging | Print whether it exists, not its value |
| Retrying forever after an error | Use controlled retries only when appropriate, with limits and delays |

---

## 12. Quick recap

- An API allows one program to communicate with another.
- A client sends a request; a server processes it and returns a response.
- HTTP methods describe the intended action: GET, POST, PUT, PATCH, and DELETE.
- Status codes tell you whether the request succeeded or failed.
- Requests makes it straightforward to send HTTP requests from Python.
- `response.json()` converts a JSON response into Python objects.
- `params` sends query parameters, `headers` sends request headers, and `json` sends a JSON request body.
- A timeout prevents a script from waiting indefinitely for a response.
- `raise_for_status()` helps detect unsuccessful HTTP responses.
- API keys and bearer tokens must be handled as secrets.
- Environment variables are one way to provide configuration without hardcoding credentials.

## 13. Check your understanding

Try answering these questions without looking back at the notes.

1. What is an API?
2. In an API interaction, what is the difference between a client and a server?
3. What is the difference between GET and POST?
4. What does HTTP status code `201` mean?
5. What is the difference between `401` and `403`?
6. What does status code `404` indicate?
7. Why should you set a timeout on an API request?
8. What does `response.json()` do?
9. What is the purpose of `raise_for_status()`?
10. How do you send query parameters with Requests?
11. How do you send a Python dictionary as a JSON request body?
12. Why should you avoid hardcoding an API token?
13. How can Python read a pretend token from an environment variable?
14. What should your script do if the API cannot be reached?

## 14. Readiness checklist

You are ready to move on when you can:

- [ ] Explain the client-server request/response cycle.
- [ ] Describe GET, POST, PUT, PATCH, and DELETE.
- [ ] Recognize the common HTTP status codes in this module.
- [ ] Install and import the Requests library.
- [ ] Send a GET request and read a JSON field.
- [ ] Send query parameters and headers.
- [ ] Send a JSON body using POST.
- [ ] Set a timeout and check the HTTP status.
- [ ] Handle a failed request without exposing secrets.
- [ ] Read a pretend API token from an environment variable.

**Module 6 complete:** You can now write Python scripts that communicate with HTTP services, inspect API responses, and handle common failures safely.
