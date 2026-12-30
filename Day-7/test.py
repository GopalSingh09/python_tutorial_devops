import boto3


"""
boto3-
-s3
-ec2
-botocore

import botocore
"""

#-------------Creating first s3 connection and bucket------------

# 1. Connect to local MinIO (identical to S3, just adding endpoint_url)
# s3 = boto3.client(
#     "s3",
#     endpoint_url="http://localhost:9000",
#     aws_access_key_id="minioadmin",
#     aws_secret_access_key="minioadmin",
#     region_name="us-east-1",
# )

# bucket_name = "my-first-bucket"
# file_name = "hello.txt"
# # 2. Create a bucket (if it doesn't already exist)
# existing_buckets = [b["Name"] for b in s3.list_buckets()["Buckets"]]
# if bucket_name not in existing_buckets:
#     s3.create_bucket(Bucket=bucket_name)
#     print(f"Created bucket: {bucket_name}")

# # # 3. Create a simple local text file
# with open(file_name, "w") as f:
#     f.write("Hello from local MinIO! This works just like Amazon S3.")

# # # 4. Upload the file to your bucket
# #object, bucket, object-key=filename/path/encoded string
# s3.upload_file(file_name, bucket_name, file_name)
# print(f"Uploaded '{file_name}' to '{bucket_name}'!")





#-------------delete a bucket-with single object-------------------

# bucket_name = "my-first-bucket"
# file_name = "hello.txt"

# # 1. Delete the specific file (object) inside the bucket
# s3.delete_object(Bucket=bucket_name, Key=file_name)
# print(f"Deleted '{file_name}' from '{bucket_name}'")

# # 2. Delete the now-empty bucket
# s3.delete_bucket(Bucket=bucket_name)
# print(f"Deleted bucket: {bucket_name}")




#---------------Deleting bucket-with multiple files
# bucket_name = "my-first-bucket"

# # 1. List all objects in the bucket
# objects = s3.list_objects_v2(Bucket=bucket_name).get("Contents", [])
# # 2. Delete all objects if any exist
# if objects:
#     delete_keys = [{"Key": obj["Key"]} for obj in objects]
#     s3.delete_objects(Bucket=bucket_name, Delete={"Objects": delete_keys})
#     print(f"Deleted {len(delete_keys)} file(s) from '{bucket_name}'")

# # 3. Delete the empty bucket
# s3.delete_bucket(Bucket=bucket_name)
# print(f"Deleted bucket: {bucket_name}")




#Example2-----------------COnfig
import os
import boto3
from dotenv import load_dotenv
from botocore.config import Config
from botocore.exceptions import ClientError, BotoCoreError, NoCredentialsError

load_dotenv()

endpoint_url = os.getenv("S3_ENDPOINT_URL")
access_key = os.getenv("S3_ACCESS_KEY")
secret_key = os.getenv("S3_SECRET_KEY")
region = os.getenv("S3_REGION", "us-east-1")
bucket_name = os.getenv("S3_BUCKET", "training2")


if not all([endpoint_url, access_key, secret_key]):
    raise SystemExit("Missing MinIO settings. Check the .env file.")

s3 = boto3.client(
    "s3",
    endpoint_url=endpoint_url,
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
    region_name=region,
    config=Config(s3={"addressing_style": os.getenv("S3_ADDRESSING_STYLE", "path")})
)

#------------listing buckets
# try:
#     response = s3.list_buckets()
#     print("Connected to the S3-compatible object store.")
#     for bucket in response.get("Buckets", []):
#         print("Bucket:", bucket["Name"])
# except ClientError as error:
#     code = error.response.get("Error", {}).get("Code", "Unknown")
#     print("S3 service error:", code)
# except BotoCoreError as error:
#     print("Boto3 could not complete the request:", error)




#----------------Creating a bucket
# try:
#     s3.create_bucket(Bucket=bucket_name)
#     print("Bucket created:", bucket_name)
# except ClientError as error:
#     code = error.response.get("Error", {}).get("Code", "Unknown")
#     if code in ("BucketAlreadyOwnedByYou", "BucketAlreadyExists"):
#         print("Bucket is already available:", bucket_name)
#     else:
#         print("Could not create bucket:", code)


#--------------Upload a file
# from pathlib import Path
# file_path = Path("hello.txt")
object_key = "practice/hello.txt"

# try:
#     s3.upload_file(str(file_path), bucket_name, object_key)
#     print("Uploaded:", object_key)
# except FileNotFoundError:
#     print("sample-upload.txt was not found.")
# except ClientError as error:
#     code = error.response.get("Error", {}).get("Code", "Unknown")
#     print("Upload failed:", code)



#-----------------List object in bucket
# try:
#     response = s3.list_objects_v2(Bucket=bucket_name)
#     objects = response.get("Contents", [])

#     if not objects:
#         print("The bucket contains no objects.")
#     else:
#         for item in objects:
#             print("Key:", item["Key"])
#             print("Size:", item["Size"], "bytes")
#             print("---")
# except ClientError as error:
#     code = error.response.get("Error", {}).get("Code", "Unknown")
#     print("Could not list objects:", code)



#--------------Read metadata of object
# try:
#     metadata = s3.head_object(Bucket=bucket_name, Key=object_key)
#     print("Content type:", metadata.get("ContentType"))
#     print("Content length:", metadata.get("ContentLength"))
#     print("Last modified:", metadata.get("LastModified"))
#     print("ETag:", metadata.get("ETag"))
# except ClientError as error:
#     code = error.response.get("Error", {}).get("Code", "Unknown")
#     print("Could not read object metadata:", code)




#--------------Download an object
# from pathlib import Path

# download_folder = Path("downloads")
# download_folder.mkdir(exist_ok=True)
# download_path = download_folder / "downloaded-sample.txt"

# try:
#     s3.download_file(bucket_name, object_key, str(download_path))
#     print("Downloaded to:", download_path)
# except ClientError as error:
#     code = error.response.get("Error", {}).get("Code", "Unknown")
#     print("Download failed:", code)

#--------------pagination:
try:
    paginator = s3.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=bucket_name):
        for item in page.get("Contents", []):
            print(item["Key"])
except ClientError as error:
    code = error.response.get("Error", {}).get("Code", "Unknown")
    print("Paginated listing failed:", code)




"""
create bucket
list bucket
delete bucket
object upload/delete/list/download
pagination
"""



#EC2


session = boto3.session(profile_name= "devps_training", region_name="ap-south-1")
ec2 = session.client("ec2")
res = ec2.describe_instance()
try:
    for res in res.get("Reservations", None):
        for instance in res.get("Instances", None):
            print(f"Instance id : {instance["IntanceId"]}")
            print(f"State : {instance["State"]["Name"]}")

except NoCredentialsError:
    print("AWS credentials were not found")

except ClientError as error:
    code = error.response.get("Error", {}).get("Code", "Unknown")
    print("Paginated listing failed:", code)