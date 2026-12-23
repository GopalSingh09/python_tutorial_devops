# Part 4: Environment Variables

## 1. What is an environment variable?

An **environment variable** is a named value available to a program in the environment where it runs.

For example, an application may use different settings in development and production.

| Setting | Development example | Production example |
|---|---|---|
| `APP_ENV` | `development` | `production` |
| `LOG_LEVEL` | `DEBUG` | `WARNING` |
| `APP_PORT` | `8000` | `8080` |

The same Python code can run in different environments and read different values.

## 2. Read a variable with os.getenv()

The `os` module provides access to operating-system features, including environment variables.

```python
import os

app_env = os.getenv("APP_ENV")

print(app_env)
```

If `APP_ENV` is set, Python returns its value. If it is missing, `os.getenv()` returns `None` by default.

## 3. Provide a default value

You can provide a default as the second argument:

```python
import os

app_env = os.getenv("APP_ENV", "development")

print("Application environment:", app_env)
```

If `APP_ENV` is missing, the program uses `"development"`.

This is useful when a setting is optional and the program needs a sensible fallback.

## 4. Read a variable with os.environ

You can also use `os.environ`:

```python
import os

app_env = os.environ.get("APP_ENV", "development")

print(app_env)
```

You may also see:

```python
app_env = os.environ["APP_ENV"]
```

This expects the variable to exist. If it is missing, Python raises `KeyError`.

For beginner scripts, `os.getenv()` is often a simple way to read a variable with a default.

## 5. Why are environment variables useful?

Imagine an application that runs on a developer's laptop and on a production server.

The development environment may use a development database and detailed debug logging.

The production environment may use a production database and less detailed logging.

Instead of changing the Python source code for each environment, the program can read settings from environment variables.

## 6. Do not put passwords in source code

Avoid writing passwords, API keys or access tokens directly inside Python files.

Unsafe example:

```python
database_password = "my-secret-password"
```

This is risky because:
- The password may be uploaded to a Git repository.
- Other people who can read the code may see it.
- The password may accidentally appear in logs or shared files.
- Changing it requires changing the source code.

A better basic approach is to read the value from the environment:

```python
import os

database_password = os.getenv("DATABASE_PASSWORD")

if database_password is None:
    print("Database password is not configured.")
else:
    print("Database password is available.")
```

Do not print the password itself.

Environment variables are useful for configuration, but they are not automatically a complete secrets-management solution. Production systems often use a dedicated secrets manager or a secure platform-provided secret store.

## 7. Set an environment variable for practice

Environment variables are usually set outside the Python program.

### Windows PowerShell

Set a variable for the current PowerShell session:

```powershell
$env:APP_ENV = "development"
```

Run Python from that same PowerShell session:

```powershell
python app.py
```

### Linux terminal

Set a variable for the current terminal session:

```bash
export APP_ENV=development
```

Then run:

```bash
python app.py
```

These commands set the variable for the current terminal session. They do not permanently configure it for every future terminal.

### Practice

Create `environment_check.py`:

```python
import os

app_env = os.getenv("APP_ENV", "development")
log_level = os.getenv("LOG_LEVEL", "INFO")

print("Environment:", app_env)
print("Log level:", log_level)
```

Run the program without setting the variables. It should use the default values.

Then set `APP_ENV` in your terminal and run the program again.

### Check your understanding

1. What is an environment variable?
2. Why might development and production use different environment variables?
3. What does `os.getenv("APP_ENV", "development")` return if `APP_ENV` is missing?
4. Why should passwords and API keys not be written directly in source code?

---