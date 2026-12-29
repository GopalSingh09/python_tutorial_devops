## 5. Send JSON with a POST request

A `POST` request is commonly used to send data to a server or create a new resource.

The Requests library provides the `json` argument. It converts a Python dictionary into JSON and sets an appropriate content type header.

```python
import requests  # Import Requests.

url = "https://jsonplaceholder.typicode.com/posts"  # Use the sample API endpoint for creating posts.
payload = {  # Create the data that we want to send to the API.
    "title": "Python API practice",  # Set the title of the sample post.
    "body": "Learning how to send JSON using Python.",  # Set the body text.
    "userId": 1  # Associate the sample post with user ID 1.
}

try:  # Start the request error-handling block.
    response = requests.post(url, json=payload, timeout=10)  # Send the dictionary as a JSON request body.
    response.raise_for_status()  # Raise an exception if the server returns a 4xx or 5xx status.
    created_post = response.json()  # Convert the JSON response into a Python dictionary.
    print("Status code:", response.status_code)  # Display the HTTP status code.
    print("Response:", created_post)  # Display the data returned by the API.
except requests.exceptions.RequestException as error:  # Handle network and HTTP status failures.
    print("Could not create the post:", error)  # Display the reason the request failed.
```

JSONPlaceholder simulates creating a post and returns a sample response. It does not permanently save the new post.

**Remember the difference:**

- `data=payload` sends form data or raw data depending on the value supplied.
- `json=payload` serializes a Python object as JSON and is usually the clearest option when an API expects a JSON body.

---