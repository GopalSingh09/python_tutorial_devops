## 3. Install and use the Requests library

### 3.1 What is Requests?

Python includes some networking capabilities, but the third-party **Requests** library makes common HTTP tasks easier to write and understand.

Install it from a terminal:

```bash
python -m pip install requests
```

If your system uses the `py` launcher on Windows, this may also work:

```bash
py -m pip install requests
```

To use the library in a Python file:

```python
import requests  # Import the Requests library so this script can send HTTP requests.
```

### 3.2 Make a basic GET request

We will use JSONPlaceholder, a public test API intended for practice. Its posts endpoint returns sample JSON data.

```python
import requests  # Import Requests so Python can communicate with the API.

url = "https://jsonplaceholder.typicode.com/posts/1"  # Store the URL of one sample post.

try:  # Start a block where request-related errors can be handled.
    response = requests.get(url, timeout=10)  # Send a GET request and wait at most 10 seconds.
    response.raise_for_status()  # Raise an exception if the server returned a 4xx or 5xx status.
    data = response.json()  # Convert the JSON response body into Python data, usually a dictionary.
    print("Status code:", response.status_code)  # Display the HTTP status code.
    print("Post title:", data["title"])  # Read and display the title field from the returned dictionary.
except requests.exceptions.Timeout:  # Handle the case where the server did not respond before the timeout.
    print("The request timed out")  # Tell the user that the request took too long.
except requests.exceptions.RequestException as error:  # Handle other request-related errors.
    print("API request failed:", error)  # Display the error so the failure can be investigated.
```

Possible output when the API is available:

```text
Status code: 200
Post title: sunt aut facere repellat provident occaecati excepturi optio reprehenderit
```

The exact response content may vary if you use a different endpoint or service.

### 3.3 Understand the important parts

| Code | Explanation |
|---|---|
| `requests.get(url)` | Sends an HTTP GET request to the URL |
| `timeout=10` | Stops waiting after 10 seconds if the request has not completed |
| `response.status_code` | Reads the HTTP status code |
| `response.raise_for_status()` | Raises an exception for HTTP 4xx and 5xx responses |
| `response.json()` | Parses a JSON response body into Python data |
| `response.text` | Reads the response body as text |

**Why use a timeout?**

Without a timeout, a script may wait for a long time if a service is slow or unreachable. Automation scripts should have sensible time limits so they do not get stuck indefinitely.

A timeout is not a guarantee that the remote server stopped processing the request. It means the client stopped waiting for the response within the configured time.

### 3.4 Read JSON returned by an API

An API often returns JSON. The Requests method `response.json()` converts valid JSON into normal Python objects.

For example, this JSON:

```json
{
    "id": 1,
    "title": "Example post",
    "completed": false
}
```

becomes a Python dictionary:

```python
{
    "id": 1,
    "title": "Example post",
    "completed": False
}
```

You can then access its fields:

```python
post_id = data["id"]  # Read the value stored under the id key.
post_title = data["title"]  # Read the value stored under the title key.
is_completed = data["completed"]  # Read the Boolean value stored under the completed key.

print(post_id)  # Display the post ID.
print(post_title)  # Display the post title.
print(is_completed)  # Display whether the post is completed.
```

Use `.get()` when a field may be missing:

```python
username = data.get("username", "Unknown")  # Read username, or use "Unknown" if the key is absent.
```

Use square brackets, such as `data["title"]`, when the field is expected to exist. If it is missing, Python raises a `KeyError`. Use `.get()` when a missing field is an acceptable possibility.

**Important:** `response.json()` can itself fail if the response body is not valid JSON. Do not assume every endpoint always returns JSON, especially when handling error responses.

---