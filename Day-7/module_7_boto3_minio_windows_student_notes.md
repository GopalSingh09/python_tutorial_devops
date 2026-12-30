# Module 7: AWS Automation with Boto3 Using MinIO
## Python for DevOps | Student Notes

**Estimated time:** 3 hours  
**Practical environment:** Windows + MinIO AIStor Free + Python + Boto3  
**Goal:** Learn how Python automates S3-compatible object storage. We will use a local MinIO server so the learner can practise without creating AWS resources or paying AWS storage charges.

> **Important current setup note (December 2026):** MinIO's original open-source Community Edition is no longer maintained. Its repository is archived and the old precompiled binaries are legacy releases. For a new Windows training setup, this guide uses **MinIO AIStor Free**, which has a free single-node license. It is not an unlimited production/high-availability offering. Review the current license terms before installing. The official Windows installation guide specifies Windows 11 Professional or Windows Server. If the learner has Windows Home, ask the instructor to prepare a supported lab machine or choose another S3-compatible local lab. Do not download old binaries from unofficial sites. [Official Windows installation](https://docs.min.io/aistor/installation/windows/install/) | [AIStor pricing and free tier](https://www.min.io/pricing) | [License details](https://docs.min.io/aistor/operations/licenses/).

---

## Learning outcomes

By the end of this module, you should be able to:

- Explain AWS, S3, Boto3, MinIO, buckets, objects, and object keys.
- Run a local S3-compatible MinIO service on Windows.
- Create a Python virtual environment and install the required packages.
- Configure the connection with a sample `.env` file.
- Use Boto3 to create a bucket, upload and download files, list objects, and read metadata.
- Use a paginator to handle large object listings.
- Understand Boto3 clients versus resources.
- Handle connection errors and S3 service errors.
- Explain how local MinIO practice differs from real AWS and why IAM permissions matter.

## 1. AWS, S3, Boto3 and MinIO

### 1.1 What is AWS?

**Amazon Web Services (AWS)** is a cloud platform. It provides services such as:

- **Amazon S3:** object storage.
- **Amazon EC2:** virtual machines.
- **IAM:** identity and access management.
- Other services for databases, networking, monitoring, and automation.

A Python script can use Boto3 to inspect and automate these services.

### 1.2 What is S3?

**Amazon Simple Storage Service (S3)** is an object storage service. It stores data as objects inside buckets.

| Term | Meaning | Example |
|---|---|---|
| Bucket | Container for objects | `devops-training` |
| Object | Stored file and its metadata | A text report |
| Object key | Object's unique name within a bucket | `reports/health-check.txt` |

An object key can contain `/` characters to create a folder-like appearance. S3 stores objects by key; these are not ordinary Windows folders.

### 1.3 What is Boto3?

**Boto3** is the AWS SDK for Python. It allows Python scripts to call AWS service APIs.

Examples:
- List S3 buckets.
- Upload and download S3 objects.
- Read object metadata.
- Inspect EC2 instances.

Install it with:

```powershell
python -m pip install boto3
```

Boto3 itself is free, but it can connect to paid AWS resources. The AWS account owner is responsible for any cloud charges.

### 1.4 What is MinIO?

**MinIO** is an object-storage server with an S3-compatible API. Boto3 can use that API to practise common S3 operations.

In this lab:
- MinIO runs on the learner's computer.
- Python and Boto3 run in a local virtual environment.
- Boto3 sends S3 requests to MinIO's local API endpoint.
- Objects are stored on the computer's disk, not in AWS.

**Important distinction:** MinIO is not Amazon S3 and does not simulate EC2. We use it for the S3 portion of the module. The EC2 section is an optional, read-only exercise that requires a real approved AWS training account.

### 1.5 What will be free?

- Python, Boto3, and `python-dotenv` are free.
- MinIO AIStor Free provides a free single-node deployment subject to its license terms.
- The lab uses local disk space and does not create AWS resources.
- No Docker Desktop subscription is required for this native Windows setup.

AIStor Free is not the same as the old MinIO Community Edition. The old Community Edition is no longer maintained. Do not use archived community binaries for a new training environment. See the official [MinIO project notice](https://github.com/minio/minio) and [AIStor Free information](https://www.min.io/pricing).

---

## 2. How the lab connects

```text
Windows computer
|
|-- MinIO AIStor Free
|   |-- S3 API:  http://127.0.0.1:9000
|   |-- Console: http://127.0.0.1:9001
|   |-- Data:    C:\devops-module-7\minio-data
|
|-- Python project
    |-- .venv
    |-- .env
    |-- s3_practice.py
    |-- sample-upload.txt
    |-- downloads\
          |
          +-- Boto3 S3 client
                  |
                  +-- sends S3 API requests to MinIO
```

| Port | Purpose |
|---|---|
| `9000` | S3 API used by Boto3 |
| `9001` | MinIO web console |

`127.0.0.1` means the service is running on the same computer.

---

## 3. Install MinIO AIStor Free on Windows

### 3.1 Check the Windows edition

The official MinIO AIStor Windows installation guide specifies **Windows 11 Professional** or **Windows Server**. Check the learner's Windows edition before class:

1. Press `Win + R`.
2. Enter `winver`.
3. Check the Windows version and edition.

If the learner has Windows Home, do not assume the official Windows installation is supported. Use an instructor-prepared supported machine or choose another local S3-compatible lab environment.

### 3.2 Create the lab folders

Open PowerShell:

```powershell
mkdir C:\devops-module-7  # Create the main folder for this module.
mkdir C:\devops-module-7\minio-data  # Create the folder where MinIO will store objects.
mkdir C:\devops-module-7\python-project  # Create the folder for the Python scripts.
```

### 3.3 Download the official Windows server

1. Open the [official MinIO AIStor Windows installation guide](https://docs.min.io/aistor/installation/windows/install/).
2. Follow its Windows download instructions.
3. Download the Windows AMD64 server executable from the official source.
4. Save it as `C:\devops-module-7\minio.exe`.

The official download command shown in the documentation is:

```powershell
Invoke-WebRequest -Uri "https://dl.min.io/aistor/minio/release/windows-amd64/minio.exe" -OutFile "C:\devops-module-7\minio.exe"
```

Only download the executable from MinIO's official domain.

### 3.4 Obtain the AIStor Free license

AIStor Free requires a license file.

1. Open the [MinIO pricing page](https://www.min.io/pricing).
2. Select the AIStor Free tier and follow the registration process.
3. Download the license file provided for the free tier.
4. Save it as:

```text
C:\devops-module-7\minio-data\minio.license
```

The free tier is intended for a single-node deployment and does not include an SLA. Check the current terms and feature limitations before using it beyond this training lab.

### 3.5 Start the local server

In PowerShell:

```powershell
$env:MINIO_ROOT_USER = "minioadmin"  # Set a local practice username for this terminal session.
$env:MINIO_ROOT_PASSWORD = "ChangeThis-Local-Only-123!"  # Set a local practice password for this terminal session.

C:\devops-module-7\minio.exe server C:\devops-module-7\minio-data --license C:\devops-module-7\minio-data\minio.license --address ":9000" --console-address ":9001"
```

Keep this PowerShell window open. The server runs in the foreground.

These credentials are training examples only. Use a unique password if the lab is shared, do not reuse these values elsewhere, and do not expose the service to the public internet.

### 3.6 Open the MinIO console

1. Open a browser.
2. Visit `http://127.0.0.1:9001`.
3. Sign in with the username and password set in the PowerShell window.
4. Explore the bucket and object areas.

Boto3 will connect to port `9000`, not the console port.

### 3.7 Stop MinIO

Return to the PowerShell window running the server and press `Ctrl + C`.

Stopping the server does not delete the files stored in `minio-data`.

---

## 4. Set up Python on Windows

Open a **second PowerShell window**. Keep the MinIO server running in the first window.

### 4.1 Check Python

```powershell
python --version  # Display the installed Python version.
```

If `python` is not recognized, install Python from [python.org](https://www.python.org/downloads/windows/), enable the option to add Python to PATH, then close and reopen PowerShell.

### 4.2 Create and activate a virtual environment

```powershell
cd C:\devops-module-7\python-project  # Move into the Python project folder.
python -m venv .venv  # Create an isolated Python environment for this project.
.\.venv\Scripts\Activate.ps1  # Activate the environment in PowerShell.
```

If PowerShell blocks activation, use this session-only setting:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass  # Allow activation scripts in this PowerShell process only.
.\.venv\Scripts\Activate.ps1  # Activate the virtual environment.
```

This changes the policy only for the current PowerShell process.

### 4.3 Install packages

```powershell
python -m pip install --upgrade pip  # Update pip inside the active virtual environment.
python -m pip install boto3 python-dotenv  # Install Boto3 and the .env loader.
```

| Package | Purpose |
|---|---|
| `boto3` | AWS SDK for Python; sends S3 API requests to MinIO |
| `python-dotenv` | Loads local settings from the `.env` file |

Check the installation:

```powershell
python -m pip show boto3  # Confirm that Boto3 is installed.
python -m pip show python-dotenv  # Confirm that python-dotenv is installed.
```

---

## 5. Create the sample .env and .gitignore files

Inside `C:\devops-module-7\python-project`, create a file named `.env` with exactly this sample content:

```dotenv
# Local MinIO connection settings for this training exercise.
S3_ENDPOINT_URL=http://127.0.0.1:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=ChangeThis-Local-Only-123!
S3_REGION=us-east-1
S3_BUCKET=devops-training
S3_ADDRESSING_STYLE=path
```

The username and password here must match the values used to start MinIO. If you change the server credentials, update the `.env` file too.

Create another file named `.gitignore`:

```gitignore
# Keep local credentials out of Git.
.env

# Do not commit the virtual environment.
.venv/

# Ignore Python cache files.
__pycache__/
*.pyc
```

**Security note:** `.env` is still a file containing credentials. Never commit it, upload it, or paste it into a public chat. `.gitignore` helps prevent accidental commits, but it does not remove a secret that was already committed.

Create a sample file from PowerShell:

```powershell
"Hello from Python and Boto3. This file is stored in local MinIO." | Set-Content sample-upload.txt
```

Your project should now look like this:

```text
python-project\
|-- .venv\
|-- .env
|-- .gitignore
|-- sample-upload.txt
|-- s3_practice.py
|-- downloads\
```

---

## 6. Boto3: client versus resource

Boto3 offers two common interfaces.

**Client:** A lower-level interface that maps closely to service API operations.

```python
s3 = boto3.client("s3")  # Create an S3 service client.
response = s3.list_buckets()  # Call the S3 ListBuckets operation.
```

**Resource:** A higher-level, object-oriented interface for supported AWS services.

```python
s3_resource = boto3.resource("s3")  # Create the higher-level S3 resource interface.
bucket = s3_resource.Bucket("devops-training")  # Represent a bucket as a resource object.
```

We will mainly use clients in this module because their operations closely match the S3 API.

---

## 7. Connect Boto3 to local MinIO

Create `s3_practice.py` in the project folder.

```python
import os  # Read configuration values from the environment.
import boto3  # Import the AWS SDK for Python.
from dotenv import load_dotenv  # Import the helper that reads the .env file.
from botocore.config import Config  # Import options for configuring the S3 client.
from botocore.exceptions import ClientError, BotoCoreError  # Import common SDK error types.

load_dotenv()  # Load .env values into the process environment.

endpoint_url = os.getenv("S3_ENDPOINT_URL")  # Read the local MinIO API address.
access_key = os.getenv("S3_ACCESS_KEY")  # Read the MinIO access key.
secret_key = os.getenv("S3_SECRET_KEY")  # Read the MinIO secret key.
region = os.getenv("S3_REGION", "us-east-1")  # Read the region or use a default.
bucket_name = os.getenv("S3_BUCKET", "devops-training")  # Read the training bucket name.

if not all([endpoint_url, access_key, secret_key]):  # Check that required settings are present.
    raise SystemExit("Missing MinIO settings. Check the .env file.")  # Stop if configuration is incomplete.

s3 = boto3.client(  # Create a Boto3 client for the S3 API.
    "s3",  # Select the S3 service.
    endpoint_url=endpoint_url,  # Direct requests to local MinIO instead of AWS.
    aws_access_key_id=access_key,  # Supply the local MinIO access key.
    aws_secret_access_key=secret_key,  # Supply the local MinIO secret key.
    region_name=region,  # Set the region used to sign requests.
    config=Config(s3={"addressing_style": os.getenv("S3_ADDRESSING_STYLE", "path")}),  # Use path-style addressing for local MinIO.
)

try:  # Start handling service and SDK errors.
    response = s3.list_buckets()  # Ask MinIO to return its bucket list.
    print("Connected to the S3-compatible object store.")  # Confirm that the request succeeded.
    for bucket in response.get("Buckets", []):  # Loop through the returned bucket records.
        print("Bucket:", bucket["Name"])  # Display each bucket name.
except ClientError as error:  # Handle an error returned by the S3 service.
    code = error.response.get("Error", {}).get("Code", "Unknown")  # Safely read the service error code.
    print("S3 service error:", code)  # Display the code without printing credentials.
except BotoCoreError as error:  # Handle SDK, configuration, or connection errors.
    print("Boto3 could not complete the request:", error)  # Display diagnostic information.
```

Run the script:

```powershell
python s3_practice.py
```

The first run may show an empty bucket list. That is expected because we have not created a bucket yet.

### Why is endpoint_url important?

For real AWS, Boto3 normally selects an AWS endpoint based on the service and region. For MinIO, we override it:

```python
endpoint_url="http://127.0.0.1:9000"
```

This directs the S3 API calls to the local MinIO server.

### Why path-style addressing?

The setting:

```python
Config(s3={"addressing_style": "path"})
```

uses a URL structure similar to:

```text
http://127.0.0.1:9000/devops-training/practice/sample-upload.txt
```

This is convenient for a local endpoint. Real AWS S3 commonly uses virtual-hosted-style addressing, so endpoint configuration can differ.

---

## 8. Create a bucket

A bucket must exist before we upload objects into it.

Add this code after creating the S3 client:

```python
try:  # Start handling bucket creation errors.
    s3.create_bucket(Bucket=bucket_name)  # Create the training bucket in local MinIO.
    print("Bucket created:", bucket_name)  # Confirm that the bucket was created.
except ClientError as error:  # Handle an error returned by the S3-compatible service.
    code = error.response.get("Error", {}).get("Code", "Unknown")  # Read the service error code.
    if code in ("BucketAlreadyOwnedByYou", "BucketAlreadyExists"):  # Check whether the bucket already exists.
        print("Bucket is already available:", bucket_name)  # Treat the existing training bucket as ready.
    else:  # Handle other errors such as access denied.
        print("Could not create bucket:", code)  # Display the error code.
```

Open the MinIO console and confirm that `devops-training` appears in the bucket list.

## 9. Upload a file

Use `upload_file()` to upload a local file.

```python
from pathlib import Path  # Import Path to work with local file paths.

file_path = Path("sample-upload.txt")  # Identify the local sample file.
object_key = "practice/sample-upload.txt"  # Choose the object's key inside the bucket.

try:  # Start handling possible upload errors.
    s3.upload_file(str(file_path), bucket_name, object_key)  # Upload the file to the selected bucket and key.
    print("Uploaded:", object_key)  # Confirm which object key was uploaded.
except FileNotFoundError:  # Handle a missing local file.
    print("sample-upload.txt was not found.")  # Explain which file is missing.
except ClientError as error:  # Handle an S3 service error.
    code = error.response.get("Error", {}).get("Code", "Unknown")  # Read the service error code.
    print("Upload failed:", code)  # Display the code without exposing credentials.
```

Confirm in the MinIO console that the object exists.

For this example:
- Bucket: `devops-training`
- Object key: `practice/sample-upload.txt`

The bucket identifies the container. The key identifies the object inside that bucket.

---

## 10. List objects in a bucket

Use `list_objects_v2()` to list objects.

```python
try:  # Start handling possible listing errors.
    response = s3.list_objects_v2(Bucket=bucket_name)  # Ask the service for objects in the training bucket.
    objects = response.get("Contents", [])  # Read the objects or use an empty list if none exist.

    if not objects:  # Check whether the bucket is empty.
        print("The bucket contains no objects.")  # Explain that there is nothing to display.
    else:  # Continue when at least one object exists.
        for item in objects:  # Loop through the returned object records.
            print("Key:", item["Key"])  # Display the object's key.
            print("Size:", item["Size"], "bytes")  # Display its size.
            print("---")  # Separate records for readability.
except ClientError as error:  # Handle an S3 service error.
    code = error.response.get("Error", {}).get("Code", "Unknown")  # Read the service error code.
    print("Could not list objects:", code)  # Display the error code.
```

### What does Contents mean?

The response contains a `Contents` field when objects are present. If the bucket is empty, the field may be missing. Using `.get("Contents", [])` avoids a `KeyError`.

---

## 11. Read object metadata

Metadata describes an object without downloading its full contents.

Use `head_object()`:

```python
try:  # Start handling metadata lookup errors.
    metadata = s3.head_object(Bucket=bucket_name, Key=object_key)  # Request metadata for the selected object.
    print("Content type:", metadata.get("ContentType"))  # Display the content type when available.
    print("Content length:", metadata.get("ContentLength"))  # Display the object size in bytes.
    print("Last modified:", metadata.get("LastModified"))  # Display the last-modified timestamp.
    print("ETag:", metadata.get("ETag"))  # Display the entity tag returned by the service.
except ClientError as error:  # Handle missing objects or access errors.
    code = error.response.get("Error", {}).get("Code", "Unknown")  # Read the service error code.
    print("Could not read object metadata:", code)  # Display the error code.
```

`head_object()` retrieves metadata. It does not download the object body.

An ETag can be useful as an identifier or change indicator, but do not always assume it is an MD5 checksum. Its meaning can vary with the upload method and storage implementation.

---

## 12. Download an object

Use `download_file()` to copy an object from MinIO to the local computer.

```python
from pathlib import Path  # Import Path to create and manage the download folder.

download_folder = Path("downloads")  # Define the local folder for downloaded files.
download_folder.mkdir(exist_ok=True)  # Create the folder if it does not already exist.
download_path = download_folder / "downloaded-sample.txt"  # Build the destination file path.

try:  # Start handling possible download errors.
    s3.download_file(bucket_name, object_key, str(download_path))  # Download the object to the local destination.
    print("Downloaded to:", download_path)  # Display where the file was saved.
except ClientError as error:  # Handle a service-side download error.
    code = error.response.get("Error", {}).get("Code", "Unknown")  # Read the service error code.
    print("Download failed:", code)  # Display the error code.
```

Open `downloads\downloaded-sample.txt` and confirm that its contents match the original file.

---

## 13. Understand pagination

Some API responses contain only a limited number of results. If there are more results, the service provides a way to request the next page.

This is called **pagination**.

Use a Boto3 paginator to list all objects:

```python
paginator = s3.get_paginator("list_objects_v2")  # Create a paginator for the S3 object-listing operation.

try:  # Start handling possible listing errors.
    for page in paginator.paginate(Bucket=bucket_name):  # Request each page until no more pages remain.
        for item in page.get("Contents", []):  # Read the objects in the current page.
            print(item["Key"])  # Display each object key.
except ClientError as error:  # Handle an error returned by the service.
    code = error.response.get("Error", {}).get("Code", "Unknown")  # Read the service error code.
    print("Paginated listing failed:", code)  # Display the error code.
```

Do not assume one API response always contains every resource. Pagination is important when working with large buckets and cloud accounts.

---

## 14. Complete S3 practice script

This script combines the main local MinIO tasks into one file. It:

1. Loads `.env`.
2. Connects to local MinIO.
3. Creates the training bucket if it does not exist.
4. Uploads the sample file.
5. Lists objects.
6. Reads object metadata.
7. Downloads the object.

Save this as `s3_practice.py`. It replaces the shorter connection-only example from Section 7.

```python
import os  # Read local configuration values.
from pathlib import Path  # Work with local file paths.
import boto3  # Import the AWS SDK for Python.
from dotenv import load_dotenv  # Load settings from .env.
from botocore.config import Config  # Configure S3 request behavior.
from botocore.exceptions import ClientError, BotoCoreError  # Handle service and SDK errors.

load_dotenv()  # Load .env values into the process environment.

endpoint_url = os.getenv("S3_ENDPOINT_URL")  # Read the local MinIO API endpoint.
access_key = os.getenv("S3_ACCESS_KEY")  # Read the MinIO access key.
secret_key = os.getenv("S3_SECRET_KEY")  # Read the MinIO secret key.
region = os.getenv("S3_REGION", "us-east-1")  # Read the region or use the default.
bucket_name = os.getenv("S3_BUCKET", "devops-training")  # Read the training bucket name.

if not all([endpoint_url, access_key, secret_key]):  # Check that required settings exist.
    raise SystemExit("Missing S3 settings. Check your .env file.")  # Stop if configuration is incomplete.

s3 = boto3.client(  # Create the S3 client used for all operations below.
    "s3",  # Select the S3 service.
    endpoint_url=endpoint_url,  # Direct requests to local MinIO.
    aws_access_key_id=access_key,  # Supply the local access key.
    aws_secret_access_key=secret_key,  # Supply the local secret key.
    region_name=region,  # Set the request-signing region.
    config=Config(s3={"addressing_style": os.getenv("S3_ADDRESSING_STYLE", "path")}),  # Use path-style addressing.
)

local_file = Path("sample-upload.txt")  # Identify the local file to upload.
object_key = "practice/sample-upload.txt"  # Choose the key for the stored object.
download_folder = Path("downloads")  # Choose the local download folder.
download_path = download_folder / "downloaded-sample.txt"  # Choose the downloaded file name.

try:  # Handle service errors and SDK connection errors.
    try:  # Check whether the training bucket is already available.
        s3.head_bucket(Bucket=bucket_name)  # Ask the service whether the bucket exists and is accessible.
        print("Training bucket already exists:", bucket_name)  # Report that the bucket is ready.
    except ClientError as error:  # Handle a failed bucket check.
        code = error.response.get("Error", {}).get("Code", "Unknown")  # Read the service error code.
        status = error.response.get("ResponseMetadata", {}).get("HTTPStatusCode")  # Read the HTTP status if present.
        if code in ("404", "NoSuchBucket") or status == 404:  # Check whether the bucket is missing.
            s3.create_bucket(Bucket=bucket_name)  # Create the missing training bucket.
            print("Created training bucket:", bucket_name)  # Confirm bucket creation.
        else:  # Do not hide access denied or other unexpected errors.
            raise  # Pass the original error to the outer handler.

    if not local_file.is_file():  # Check that the file to upload exists.
        raise FileNotFoundError(f"Could not find {local_file}")  # Stop with a useful local file error.

    s3.upload_file(str(local_file), bucket_name, object_key)  # Upload the sample file to MinIO.
    print("Uploaded object:", object_key)  # Confirm the uploaded key.

    response = s3.list_objects_v2(Bucket=bucket_name)  # Request objects in the training bucket.
    for item in response.get("Contents", []):  # Loop through returned object records.
        print("Object:", item["Key"], "| Size:", item["Size"], "bytes")  # Display key and size.

    metadata = s3.head_object(Bucket=bucket_name, Key=object_key)  # Read metadata without downloading the body.
    print("Content length:", metadata.get("ContentLength"))  # Display the object's size.
    print("Last modified:", metadata.get("LastModified"))  # Display its last-modified timestamp.

    download_folder.mkdir(exist_ok=True)  # Create the download folder if necessary.
    s3.download_file(bucket_name, object_key, str(download_path))  # Download the object to the computer.
    print("Downloaded object to:", download_path)  # Display the download location.

except FileNotFoundError as error:  # Handle a missing local sample file.
    print("Local file error:", error)  # Explain which local file is missing.
except ClientError as error:  # Handle an S3-compatible service error.
    code = error.response.get("Error", {}).get("Code", "Unknown")  # Read the service error code.
    print("S3 service error:", code)  # Display the code without printing credentials.
except BotoCoreError as error:  # Handle SDK, configuration, and connection errors.
    print("Boto3 error:", error)  # Display diagnostic information.
```

Run it:

```powershell
python s3_practice.py
```

Run it more than once. The bucket should be reused rather than recreated. The sample object will be uploaded again and the downloaded file will be replaced.

---

## 15. What about EC2?

MinIO provides S3-compatible object storage. It does **not** simulate AWS EC2.

The following is an AWS-only, read-only example. Do not run it unless the instructor has configured an approved AWS training account and profile.

### 15.1 Configure a named AWS profile

Install the AWS CLI from the [official AWS CLI installation guide for Windows](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), if it is not already installed.

Configure a named profile:

```powershell
aws configure --profile devops-training
```

The CLI asks for:
- AWS Access Key ID
- AWS Secret Access Key
- Default region
- Default output format

Use credentials issued for an approved training account. Never ask the student to send credentials to the instructor or paste them into a Python file.

### 15.2 Read-only EC2 inspection

The profile needs permission to call `ec2:DescribeInstances`.

```python
import boto3  # Import the AWS SDK for Python.
from botocore.exceptions import ClientError, NoCredentialsError  # Import common AWS errors.

try:  # Start handling possible AWS errors.
    session = boto3.Session(profile_name="devops-training", region_name="ap-south-1")  # Use the training profile and region.
    ec2 = session.client("ec2")  # Create a client for the EC2 service.
    response = ec2.describe_instances()  # Request instance information without modifying resources.

    for reservation in response.get("Reservations", []):  # Loop through groups of returned instances.
        for instance in reservation.get("Instances", []):  # Loop through each instance in a group.
            print("Instance ID:", instance["InstanceId"])  # Display the instance identifier.
            print("State:", instance["State"]["Name"])  # Display the current instance state.
            print("---")  # Separate instance records.
except NoCredentialsError:  # Handle a missing AWS identity.
    print("AWS credentials were not found. Check the training profile.")  # Explain the missing credentials.
except ClientError as error:  # Handle an AWS service error such as access denied.
    code = error.response.get("Error", {}).get("Code", "Unknown")  # Read the AWS error code.
    print("AWS request failed:", code)  # Display the code without revealing credentials.
```

This code only describes instances. It does not start, stop, reboot, or terminate them.

**If no approved AWS training account is available, skip this section.** The MinIO exercises cover the S3 learning objectives.

---

## 16. AWS credentials, IAM and least privilege

When Boto3 connects to real AWS, it needs an AWS identity.

Common credential sources include:
- An IAM role attached to an AWS compute service.
- A named AWS CLI profile configured on the computer.
- Environment variables supplied securely by the execution environment.
- Other providers in Boto3's standard credential chain.

### IAM basics

**IAM (Identity and Access Management)** controls who can access AWS resources and which actions they can perform.

- **IAM user:** An identity that can have credentials and permissions.
- **IAM role:** An identity that an approved user or service can assume.
- **Policy:** A document that grants or denies permissions.
- **Least privilege:** Give an identity only the permissions required for its task.

Examples of S3 permissions:
- Listing buckets requires an appropriate bucket-listing permission.
- Listing objects requires permission to list the specific bucket.
- Downloading an object requires permission to retrieve that object.
- Uploading an object requires permission to put an object.

A learner may be allowed to list a bucket but still be denied permission to download an object.

### Safety rules

1. Never put AWS access keys in Python source code.
2. Never commit `.env` or credential files to Git.
3. Never share keys in screenshots, messages, or class notes.
4. Use a training account or sandbox.
5. Start with read-only operations.
6. Do not create, delete, or modify real AWS resources without approval.
7. Prefer an IAM role or named profile where appropriate.
8. Give the learner only the permissions needed for the exercise.

The local MinIO credentials in `.env` are for MinIO only. They are not AWS credentials.

---

## 17. Common errors and troubleshooting

| Error or symptom | Possible reason | What to check |
|---|---|---|
| Connection refused | MinIO is not running | Check the server window and port `9000` |
| Could not connect to endpoint URL | Wrong endpoint or server unavailable | Check `S3_ENDPOINT_URL` |
| `AccessDenied` | Identity lacks permission | Check the MinIO user/policy or AWS IAM policy |
| Invalid access key or signature | Credentials or signing configuration do not match | Compare `.env` with MinIO's configured credentials |
| Bucket does not exist | Bucket has not been created or name is wrong | Check `S3_BUCKET` |
| Object not found | Object key is incorrect | Check the complete key and prefix |
| `ModuleNotFoundError: boto3` | Boto3 is not installed in the active environment | Activate `.venv` and install Boto3 |
| `.env` values are missing | File is misplaced or named incorrectly | Confirm it is `.env` and `load_dotenv()` runs |
| PowerShell blocks virtual environment activation | Script execution is restricted | Use the session-only command in Section 4 |

Useful connection checks:

```powershell
Test-NetConnection 127.0.0.1 -Port 9000  # Check whether the local S3 API port is reachable.
Test-NetConnection 127.0.0.1 -Port 9001  # Check whether the console port is reachable.
```

Check Boto3 installation:

```powershell
python -c "import boto3; print(boto3.__version__)"  # Import Boto3 and display its installed version.
```

Do not solve credential errors by printing secrets or sharing them.

---

## 18. Student practice

Complete these exercises in order using the local MinIO environment.

### Exercise 1: Connect

1. Start MinIO.
2. Activate the Python virtual environment.
3. Run the connection example.
4. Explain why `endpoint_url` is required for MinIO.
5. Explain what the access key and secret key are used for.

### Exercise 2: Create a bucket

1. Create a bucket named `devops-training`.
2. Open the MinIO console.
3. Confirm that the bucket exists.
4. Run the script again and handle the already-existing bucket case.

### Exercise 3: Upload a file

1. Create `sample-upload.txt`.
2. Upload it with the key `practice/sample-upload.txt`.
3. Confirm the object appears in the MinIO console.
4. Explain the difference between a bucket name and an object key.

### Exercise 4: List objects

1. List the objects in the training bucket.
2. Print each object's key and size.
3. Explain why the response may contain an empty `Contents` list.

### Exercise 5: Read metadata

1. Call `head_object()`.
2. Print the content length and last-modified time.
3. Explain why this does not download the object body.

### Exercise 6: Download

1. Download the object into a `downloads` folder.
2. Open the downloaded file.
3. Compare its contents with the original.

### Exercise 7: Handle a failure

1. Change the object key to a name that does not exist.
2. Try to read its metadata.
3. Catch `ClientError`.
4. Print the error code.
5. Explain what a missing-object error means.

### Exercise 8: Pagination

1. Use a paginator with `list_objects_v2`.
2. Print all object keys.
3. Explain why pagination matters when a bucket contains many objects.

### Optional AWS exercise

Only if an approved AWS training account is available:

1. Configure a named AWS profile.
2. Confirm the identity using the AWS CLI if permitted.
3. Use Boto3 to describe EC2 instances.
4. Print instance IDs and states.
5. Do not start, stop, or terminate any instance.

---

## 19. Check your understanding

1. What is Boto3?
2. What is Amazon S3 used for?
3. What is MinIO, and why are we using it?
4. Does MinIO simulate AWS EC2?
5. What is the difference between a bucket and an object key?
6. What is the difference between a Boto3 client and a resource?
7. Why do we set `endpoint_url` when connecting to MinIO?
8. What does `upload_file()` do?
9. What does `download_file()` do?
10. What does `head_object()` return?
11. Why might an S3 response need pagination?
12. What does `ClientError` help us handle?
13. Why should AWS credentials not be hardcoded?
14. What does least privilege mean?
15. Why should the EC2 example only run in an approved AWS training account?

## 20. Readiness checklist

- [ ] Explain what Boto3 does.
- [ ] Explain how MinIO provides a local S3-compatible API.
- [ ] Start and stop MinIO on Windows.
- [ ] Create and activate a Python virtual environment.
- [ ] Install Boto3 and python-dotenv.
- [ ] Configure the local connection using `.env`.
- [ ] Explain why `.env` must not be committed to Git.
- [ ] Create a bucket.
- [ ] Upload and list objects.
- [ ] Read object metadata.
- [ ] Download an object.
- [ ] Use a paginator to list all objects.
- [ ] Catch and explain common Boto3 errors.
- [ ] Explain the difference between local MinIO and real AWS.
- [ ] Explain why IAM and least privilege matter.

**Module 7 complete:** You can now use Python and Boto3 to automate common S3-compatible object-storage tasks locally, understand the path to AWS S3, and recognize the safety requirements for real cloud automation.
