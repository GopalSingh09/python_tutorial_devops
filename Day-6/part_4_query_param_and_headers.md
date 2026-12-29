## 4. Query parameters and headers

### 4.1 Query parameters

Query parameters send additional values as part of a URL. They are often used for filtering, searching, pagination, or selecting a specific result.

For example:

```text
https://jsonplaceholder.typicode.com/posts?userId=1
```

Here, `userId=1` is a query parameter.

With Requests, pass query parameters using the `params` argument:

```python
import requests  # Import the library used to send HTTP requests.

url = "https://jsonplaceholder.typicode.com/posts"  # Use the endpoint that returns sample posts.
params = {"userId": 1}  # Create a dictionary containing the query parameter and its value.

try:  # Start error handling for the API call.
    response = requests.get(url, params=params, timeout=10)  # Send the query parameter with the GET request.
    response.raise_for_status()  # Check whether the server returned an unsuccessful HTTP status.
    posts = response.json()  # Convert the JSON response into a Python list of dictionaries.
    print("Number of posts:", len(posts))  # Display how many posts were returned.
except requests.exceptions.RequestException as error:  # Catch timeout, connection, and HTTP status errors.
    print("Could not retrieve posts:", error)  # Display the reason the request failed.
```

Requests builds and encodes the query string for you. This is safer and clearer than manually joining values into the URL.

### 4.2 Headers

Headers provide extra information about a request.

Common examples:

- `Accept`: Tells the server which response format the client prefers.
- `Content-Type`: Describes the format of data being sent in the request body.
- `Authorization`: Carries authentication information, when required by the API.

Example:

```python
import requests  # Import Requests.

url = "https://jsonplaceholder.typicode.com/posts/1"  # Set the sample API endpoint.
headers = {"Accept": "application/json"}  # Tell the server that the client prefers a JSON response.

try:  # Start the request error-handling block.
    response = requests.get(url, headers=headers, timeout=10)  # Send the GET request with the custom header.
    response.raise_for_status()  # Raise an exception if the response has a 4xx or 5xx status.
    print("Status code:", response.status_code)  # Display the response status.
except requests.exceptions.RequestException as error:  # Handle request-related failures.
    print("Request failed:", error)  # Display the error details.
```

Headers do not automatically grant access. For example, adding an `Authorization` header only helps if the API expects the credential and the credential is valid.

---