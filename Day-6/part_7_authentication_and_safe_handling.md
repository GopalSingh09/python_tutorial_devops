## 7. Authentication and safe handling

Some APIs are public. Others require authentication to identify the client and control access.

### 7.1 API keys and bearer tokens

Two common authentication approaches are:

- **API key:** A secret value issued by a service. An API may expect it in a request header or query parameter. Follow that service's documentation.
- **Bearer token:** A token sent in an HTTP `Authorization` header, commonly in this format:

```text
Authorization: Bearer YOUR_TOKEN
```

A valid token does not automatically grant every permission. The API decides what the token is allowed to access.

### 7.2 Never hardcode a real secret

Do not place real API keys or bearer tokens directly in Python source code.

Avoid this:

```python
API_TOKEN = "real-secret-token-here"  # Do not store a real secret directly in source code.
```

A secret committed to Git may remain in the repository history even after the line is deleted. Never share real tokens in screenshots, chat messages, public repositories, or course exercises.

### 7.3 Read a token from an environment variable

An environment variable lets a script read configuration supplied by the environment where it runs.

The example below uses a pretend token. It is not a real credential.

```python
import os  # Import os so Python can read environment variables.
import requests  # Import Requests so Python can send the API request.

api_token = os.getenv("PRACTICE_API_TOKEN")  # Read the pretend token from an environment variable.

if not api_token:  # Check whether the variable is missing or empty.
    print("PRACTICE_API_TOKEN is not set.")  # Explain what configuration is missing.
else:  # Continue only when a value was supplied.
    headers = {"Authorization": f"Bearer {api_token}"}  # Build the bearer-token header.
    print("A practice token is available.")  # Confirm that a value exists without printing the token.
```

Notice that the script does not print the token itself.

#### Set a pretend environment variable for practice

**Windows PowerShell:**

```powershell
$env:PRACTICE_API_TOKEN = "fake-training-token"
python api_auth_demo.py
```

**Windows Command Prompt:**

```cmd
set PRACTICE_API_TOKEN=fake-training-token
python api_auth_demo.py
```

**Linux or macOS terminal:**

```bash
export PRACTICE_API_TOKEN="fake-training-token"
python api_auth_demo.py
```

These commands set the variable for the current terminal session. The variable may need to be set again in a new terminal.

The pretend token is only for learning how environment variables work. Do not send it to a real service.

### 7.4 Practice with a safe API

Use a public test service such as JSONPlaceholder for this module:

- `https://jsonplaceholder.typicode.com/posts/1`
- `https://jsonplaceholder.typicode.com/posts?userId=1`
- `https://jsonplaceholder.typicode.com/posts`

These endpoints are suitable for learning GET requests, query parameters, and simulated POST requests. They do not require a real API token.

---