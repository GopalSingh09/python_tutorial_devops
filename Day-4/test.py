import subprocess

# result = subprocess.run(["python", "--version"], shell=False, capture_output = True)
# # subprocess.run("python --version", shell=True)      #Powershell

# print(f"Exit code : {result.returncode}")

# #capture command output
# print(f"Output: {result.stdout}")

"""
result.stdout: standard output
result.args: arguments
result.stderr: error
result.returncode: exit status
"""


# result = subprocess.run(["python", "--version"], capture_output = True, text=True)
# print(f"output: {result.stdout}")

"""
0: no error
non-zero: error
"""
# try:
#     result = subprocess.run(["python", "-version"], shell=False, capture_output = True, check=True)
#     print(result.stdout or result.stderr)
# except subprocess.CalledProcessError as err:
#     print("The command failed")
#     print(f"exit code: {err.returncode}")
#     print(f"Error out: {err.stderr}")



#timeout

# try:
#     result = subprocess.run(["python", "-c", "import time; time.sleep(15)"], 
#                             shell=False, 
#                             capture_output = True, 
#                             check=True,
#                             timeout = 10
#                             )

#     print(result.stdout or result.stderr)

# except subprocess.TimeoutExpired:
#     print("The command took too long.")

"""
task1: COMMANDS1->3:50->20min->10min->exit, task1/alternate
task2: COMMANDS2->4pm

task1->task2
"""


#handling a command that cannot be started
#start my python
# try:
#     result = subprocess.run(["start-my-python-file"], capture_output=True, text=True, timeout=10)
# print(f"Exit code: {result.returncode}")
# except FileNotFoundError:
#     print("The command could not be found.")
# except subprocess.TimeoutExpired:
#     print("The command took too long.")


"""
subprocess.run(["python", "--version"])-> safe
subprocess.run(["python --version"], shell=True)->danger(injection->input)
"""



#Reading basic command line arguments

# import sys

# print(sys.argv)





"""
argparse: 
-define argument names
-Make args required or optional
-display help info
-Error show
"""

# python greet.py --name gopal


"""
subprocess: run the command
sys: access command args
argparse: create args
"""


# import sys

# print("Task in progress")
# #error
# #restart/alternative

# sys.exit(0)

# print("bye bye")



import sys
from pathlib import Path

file_path = Path("justice.log")

if not file_path.exists():
    print("error: file not found")
    sys.exit(1)

print("file found")
#echo $?->linux
#window->$LASTEXITCODE

#API->GENAI
