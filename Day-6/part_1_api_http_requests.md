# Module 6: APIs and HTTP Requests
## Python for DevOps | Student Notes

**Estimated time:** 2 hours  
**Module goal:** Learn how Python communicates with other services over HTTP. These skills are useful when building monitoring scripts, checking cloud services, collecting deployment information, and automating infrastructure tasks.

---

## Learning outcomes

By the end of this module, you should be able to:

- Explain what an API is and describe the client-server request/response cycle.
- Recognize the purpose of common HTTP methods.
- Identify common HTTP status codes.
- Send HTTP requests from Python using the `requests` library.
- Read JSON data returned by an API.
- Send query parameters, headers, and JSON request bodies.
- Set timeouts and handle common request failures.
- Read a pretend API token from an environment variable without hardcoding it.

## 1. What is an API?

### 1.1 API meaning

An **API (Application Programming Interface)** is a way for one program to communicate with another program through an agreed set of rules.

For example:

- A Python monitoring script asks a server for its health status.
- A deployment script asks a cloud service to list virtual machines.
- A website asks a backend service for a user's profile.
- A Python script sends information to a service to create a record.

An API defines what requests can be sent and what kind of responses can be expected.

### 1.2 Client and server

In a typical API interaction:

- **Client:** The program that sends a request. In our examples, the Python script is the client.
- **Server:** The system that receives the request, processes it, and sends a response.
- **Request:** The message sent by the client. It can include a URL, HTTP method, headers, query parameters, and sometimes a body.
- **Response:** The message returned by the server. It usually includes a status code, headers, and sometimes response data.

Example flow:

1. A Python script sends a `GET` request to an API.
2. The API server receives and processes the request.
3. The server sends a response.
4. Python checks the response status and reads the returned data.

Think of it as asking a service desk for information: the client makes a request, the server handles it, and the response tells the client what happened.

### 1.3 What is HTTP?

**HTTP (Hypertext Transfer Protocol)** is a common protocol used for communication between clients and web servers.

An HTTP request usually contains:

| Part | Purpose |
|---|---|
| URL | Identifies the API endpoint |
| Method | Describes the intended action |
| Headers | Provide additional information, such as content type or authentication |
| Query parameters | Add filters or options to the URL |
| Body | Carries data sent to the server, commonly with POST or update requests |

An HTTP response commonly contains:

| Part | Purpose |
|---|---|
| Status code | Indicates the result of the request |
| Headers | Provide response metadata |
| Body | Contains returned data, an error message, or other content |

### 1.4 Common HTTP methods

HTTP methods describe what the client wants to do.

| Method | Meaning | Example use |
|---|---|---|
| `GET` | Read information | Get a server's status |
| `POST` | Send or create information | Create a deployment record |
| `PUT` | Replace or update a resource | Replace a configuration record |
| `PATCH` | Partially update a resource | Change only a server's status |
| `DELETE` | Remove a resource | Delete a test record |

For this module, focus on understanding the purpose of each method. The practical examples will mainly use `GET` and `POST`.

**Important:** A method describes the intended operation. Whether the server permits it depends on that API's rules and your permissions.

---