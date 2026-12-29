## 8. Demonstration: Check whether an API responds

The following example uses the GitHub API root endpoint. It checks whether the endpoint responds and reads a field from its JSON response.

```python
import requests  # Import Requests so the script can send an HTTP request.

url = "https://api.github.com"  # Store the GitHub API root endpoint.

try:  # Begin handling possible request failures.
    response = requests.get(url, timeout=10)  # Send a GET request and wait at most 10 seconds.
    response.raise_for_status()  # Raise an exception if the server returned a 4xx or 5xx status.
    data = response.json()  # Convert the JSON response body into a Python dictionary.
    print("GitHub API responded successfully")  # Confirm that the request completed successfully.
    print("Public URL:", data.get("repository_url"))  # Display the repository endpoint template if present.
except requests.exceptions.Timeout:  # Handle a request that exceeds the timeout.
    print("The request timed out")  # Display a timeout message.
except requests.exceptions.RequestException as error:  # Handle other request-related errors.
    print("API request failed:", error)  # Display the reason the request failed.
except requests.exceptions.JSONDecodeError:  # Handle a response body that is not valid JSON.
    print("The API returned a response that was not valid JSON.")  # Explain the parsing problem.
```

The `repository_url` value is an endpoint template provided by the GitHub API. It is not the URL of one specific repository.

---