#Building paths with pathlib
from pathlib import Path
folder = Path("logs")
file_path = folder/"application.log"

# print(file_path)
"""
Path.cwd(): return current working directory
Path.exists(location): is exists
Path.is_file(): file 
Path.is_dir(): directory
Path.mkdir(): 
Path.iterdir():
Path.rename():
Path.unlink(): 
"""

#File operations

#Read - Write
#operations: r: read, w: write, a:append, x: new, "rw"
#open(location/path, operation)
# file = open("testing_folder/file1.txt", "r", encoding="utf-8")
# print(file)
# print(file.read())
# file.close()

#read
# with open("testing_folder/file1.txt", "r", encoding="utf-8") as file:
#     content = file.read()
#     print(content)

"""
INFO: Server started on port 8000
WARNING: High memory usage detected
ERROR: Database connection faild
INFO: Retrying connection...
"""
#write mode

# with open("testing_folder/file1.txt", "w", encoding="utf-8") as file:
#     file.write("Python is useful for devOps.")


# #append mode
# with open("testing_folder/file1.txt", "a", encoding="utf-8") as file:
#     file.write("\nThis is another line")

#read all lines into a list
# with open("testing_folder/file1.txt", "r", encoding="utf-8") as file:
#     content = file.readlines()

# print(content)
# with open("testing_folder/file1.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         print(line.strip())

"""
Python is useful for devOps.
This is another line
INFO: Server started on port 8000
WARNING: High memory usage detected
ERROR: Database connection faild
INFO: Retrying connection...
"""
# with open("testing_folder/file1.txt", "w", encoding="utf-8") as file:
#     file.write("server1\n")
#     file.write("server2\n")
#     file.write("server3\n")


# log_lines = ["server1", "server2", "server3"]

# with open("testing_folder/file1.txt", "w", encoding="utf-8") as file:
#     file.writelines(log_lines)



# file_path = Path("testing_folder/file2.txt")
# with file_path.open("r", encoding="utf-8") as file:
#     content = file.read()
#     #opr1
#     #opr1
    
# print(content)



#check whether a path exists
# path = Path("testing_folder/file1.txt")
# if path.exists():
#     print("path found")
# else:
#     print("Not found")


#path is a file or folder

# path = Path("testing_folder")
# if path.is_file():
#     print("this is a file.")
# elif path.is_dir():
#     print("this is a folder")
# else:
#     print("Neither a file nor folder")

#items inside a folder

# folder = Path(".")
# for item in folder.iterdir():
#    print(item)


# #creating a folder
# folder = Path("logs")
# folder.mkdir(exist_ok=True)

# print("log folder created")



#rename file
# old_file = Path("change_me.txt")
# new_file = Path("changed.txt")

# if old_file.exists():
#     old_file.rename(new_file)
#     print("file renamed")
# else:
#     print("file not found")


# new_file = Path("changed.txt")

# if new_file.is_file():
#     new_file.unlink()
#     print("File removed")
# else:
#     print("no file found")




#shutil
#copy a file
import shutil

# source = Path("testing_folder/file1.txt")
# destination = Path("testing_folder/file2.txt")

# shutil.copy2(source, destination)

#copy a folder

#copytree()
# ENV_PATH= "testing_folder/another"
# source_folder = Path()
# destination_folder = Path("testing_folder/first")

# shutil.copytree(source_folder, source_folder, dirs_exist_ok = True)
# print("folder copied")
# except Exception as e:



#Accesing variable using os module


import os
from dotenv import load_dotenv

load_dotenv()
# app_env = os.getenv("APP_ENV", "Dev")#data: URI = None
# print(app_env)



# app_name = os.environ.get("APP_ENV", "dev")#keyerror
# print(app_name)
