## 2. HTTP status codes

A status code is a number returned by the server to describe the result of an HTTP request.

### 2.1 Common status codes

| Code | Meaning | What it usually tells you |
|---|---|---|
| `200 OK` | Success | The request completed successfully |
| `201 Created` | Created | A new resource was created |
| `400 Bad Request` | Invalid request | The server could not process the request as sent |
| `401 Unauthorized` | Authentication required or invalid | Credentials are missing or not accepted |
| `403 Forbidden` | Access forbidden | The server understood the request but refuses access |
| `404 Not Found` | Not found | The requested endpoint or resource does not exist |
| `429 Too Many Requests` | Rate limit reached | Too many requests were sent in a period of time |
| `500` range | Server-side error | Something went wrong while the server handled the request |

### 2.2 Status code groups

Status codes are grouped by their first digit:

- **2xx:** The request was successful.
- **3xx:** The client may need to follow a redirect or take another navigation step.
- **4xx:** The request has a client-side problem, such as invalid input or missing permission.
- **5xx:** The server failed while trying to handle a valid-looking request.

### 2.3 Why should a script check the status code?

A request can reach a server and still fail. For example, a server can respond with `404` or `500`.

Do not assume that receiving a response means the operation succeeded. Check the status code before treating the returned data as a successful result.

The `requests` library provides `raise_for_status()`. It raises an exception for unsuccessful HTTP status codes (4xx and 5xx), which makes it easier to handle failures.

---