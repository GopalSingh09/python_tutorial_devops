## 6. Handle API failures safely

API calls can fail for several reasons:

- The internet connection is unavailable.
- The server is down or unreachable.
- The server takes too long to respond.
- The URL or endpoint is incorrect.
- The server rejects the request with a 4xx or 5xx status.
- The response body is not valid JSON.
- The API requires authentication or a permission that the client does not have.

### 6.1 Common Requests exceptions

| Exception | Typical meaning |
|---|---|
| `requests.exceptions.Timeout` | The request exceeded its timeout |
| `requests.exceptions.ConnectionError` | A connection could not be established or was interrupted |
| `requests.exceptions.HTTPError` | `raise_for_status()` detected an unsuccessful HTTP status |
| `requests.exceptions.RequestException` | Base class for many Requests-related errors |
| `requests.exceptions.JSONDecodeError` | The response body could not be decoded as JSON |

The exact exception depends on what went wrong. Catch a specific exception when you need different behavior for that failure. Catch `RequestException` for a general request failure.

### 6.2 A safer GET request example

```python
import requests  # Import Requests so we can call the API.

url = "https://jsonplaceholder.typicode.com/posts/1"  # Store the endpoint we want to call.

try:  # Begin handling possible API errors.
    response = requests.get(url, timeout=10)  # Send a GET request with a 10-second timeout.
    response.raise_for_status()  # Stop normal processing if the HTTP status is 4xx or 5xx.
    data = response.json()  # Parse the response body as JSON.
    print("Post title:", data.get("title", "Title not provided"))  # Safely read the title field.
except requests.exceptions.Timeout:  # Handle a request that takes too long.
    print("The API did not respond within 10 seconds.")  # Explain the timeout.
except requests.exceptions.HTTPError as error:  # Handle an unsuccessful HTTP status code.
    print("The API returned an HTTP error:", error)  # Display the HTTP error.
except requests.exceptions.ConnectionError:  # Handle a network connection problem.
    print("Could not connect to the API. Check the network or server.")  # Suggest what to investigate.
except requests.exceptions.JSONDecodeError:  # Handle a response that is not valid JSON.
    print("The API response was not valid JSON.")  # Explain why parsing failed.
except requests.exceptions.RequestException as error:  # Handle any other Requests-related failure.
    print("The request failed:", error)  # Display the remaining request error.
```

This example is intentionally explicit so you can see the different failure types. In a small script, one `RequestException` handler may be enough.

**Good automation habits:**

1. Set a timeout on network requests.
2. Check the HTTP status before using a response as successful data.
3. Handle connection and parsing failures.
4. Print useful error information without exposing secrets.
5. Avoid retrying continuously when a service is failing or rate-limiting you.

---