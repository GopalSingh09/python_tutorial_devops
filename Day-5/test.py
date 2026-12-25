# data = {
#     key: ""
#     key : []
#     key: 2
#     key: True
#     key :null=None
# }
#read
import json

# with open("sample_files/jsons/application.json", "r", encoding="utf-8") as file:
#     application_data = json.load(file)

#     # json.dump(dict())

# print(application_data)
# print(type(application_data))

"""
json                Python value
object ->           dict()
Array ->            list()
String  ->          str()
number ->           int()/float()
true/false ->       True/False
null ->             None
"""

#json text (dict like) -> import in python -> json string -> load-> convert json string to python 


# json_text = '{"app":"payment-service", "replica":2}'
# print(type(json_text))

# config = json.loads(json_text)

# print(config)
# print(type(config))

# print(config.get("app", ""))



#write
#dump, dumps

# config = {
#     "app":"payment",
#     "environment":"dev",
#     "replicas":2,
#     "running": False
# }
#dump
# with open("sample.json", "w", encoding="utf-8") as file:
#     json.dump(config, file, indent=4)
# print("saved.")



#dumps
# json_text = json.dumps(config, indent=4)

# print(json_text)
# print(type(json_text))

"""
load(file): read json from a file
loads(file): read json from a string->api response
dump(data, file): write json to a file
dumps(data): python object->convert->json object
"""





# with open("sample_files/jsons/nested_config.json", "r", encoding="utf-8") as file:
#     data = json.load(file)

# print(data)
# print(data["app"])
# print(data["database"]["host"])   

# print(data["replica"][0])   #2


# invalid_json_text = '{"app":"payment",}'

# try:
#     config = json.loads(invalid_json_text)
#     print(config)
# except json.JSONDecodeError:
#     print("The json data is invalid")



#-----------------------------YAML
#pip install pyyaml


#Read-> yaml.safe_load()

import yaml

# with open("sample_files/yamls/config.yaml", "r", encoding="utf-8") as file:
#     data = yaml.safe_load(file)

# print(data)
# print(type(data))
# print(data["app"])



#write-> yaml.safe_dump()

# config = {
#     "app":"payment",
#     "environment":"dev",
#     "replicas":2,
#     "running": False
# }


# with open("sample1.yaml", "w", encoding="utf-8") as file:
#     yaml.safe_dump(config, file, sort_keys=False)

# print("saved.")

# with open("sample_files/yamls/nested_config.yaml", "r", encoding="utf-8") as file:
#     data = yaml.safe_load(file)

# print(data)
# print(data["database"]["port"])
# print(data["servers"][1])

"""
-nested value->wrong indentation level
-list:
    - Value
-unsafe: safe_FUNCTION()
"""


#CSV
#csv

import csv

#read
#[]->csv
"""
[
    [element1, element2, element3],->header
    [row1element1, row1element2, row1element3]->value row
]
"""

# with open("sample_files/csv/servers.csv", "r", encoding="utf-8") as file:
#     reader = csv.reader(file) #listReader

#     for row in reader:
#         print(row)
"""
row0: value-> key, ke2

{
row1: {
"key":row[0], key2: row[1]} 
}
"""
# with open("sample_files/csv/servers.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)

#     for row in reader:
#         print(row["name"])
#         print(row["ip_address"])
#         print("-------------------")



#list->write

# with open("sample2.csv", "w", encoding="utf-8") as file:
#     writer = csv.writer(file)

#     writer.writerow(["name", "ip_address", "status"])
#     writer.writerow(["server1", "192.10.0.1", "running"])
#     writer.writerow(["server2", "192.10.0.2", "stop"])

# print("saved")

#dict->write
# fieldname= ["name", "env", "status"]
# with open("sample2.csv", "w", encoding="utf-8", newline="") as file:
#     writer = csv.DictWriter(file, fieldnames=fieldname)
#     #first row->header
#     writer.writeheader()
#     #second row
#     writer.writerow({
#         "name":"payment",
#         "env": "prod",
#         "status":"active"
#     })
#     #third row
#     writer.writerow({
#             "name":"ai",
#             "env": "dev",
#             "status":"active"
#         })
    

# print("saved")

#regular expression-> regex

import re


# log_line = "2026-12-17 ERROR payment service unavailable"

# match = re.search(r"ERROR", log_line)

# if match:
#     print("an error was found: ")
#     print(f"match: {match}")

# else:
#     print("Nothing")


"""
patterns
"WORD": exact search: ERROR 
\d: 0 to 9: 7
\w: server_01
. : a-z, A-z, @2,2 : "\n"
+ : \d+: 123
{COUNT}: \d{3}-> 122/12a4
{1,3}: \d{1,3}-> 1, 2, 3, !4
\s-> whitespace
"""

#example

message = "Service failed with error code 503"
# #codeNNN-> code NNN
# match = re.search(r"code\s\d{3}", message)

# if match:
#     print(f"Matched: {match.group()}")


#\d-> 0-9.\d+-> \d\d\d......... 

#\d\d\d

#1000: \d\d\d\d
# match = re.search(r"\d+", message)

# if match:
#     print(f"code: {match.group()}")


#findall()

# log_line = "web-01 handled 100 requests and we-02 handled 90 requests"

# numbers = re.findall(r"\d+", log_line)

# print(numbers)



#extract dates

"""
\d:  int
+: repeat
{range}

YYYY-MM-DD
NNNN-MM-ZZ
4 - 2 - 2




"""

# log_lines = "2026-12-23 10:16:12 WARN  [auth] High memory usage detected (82%)\n2026-12-24 10:15:01 INFO  [main] Starting application server on port 8080\n2026-12-25 10:15:04 INFO  [db] Connected to primary database successfully"

# dates = re.findall(r"\d{4}-\d{2}-\d{2}", log_lines)
# print(dates)

# pattern = r"\d{1,3}.\d{1,3}.\d{1,3}.\d{1,3}"

# """
# 192.100.100.100
# 000.000.000.000

# 192.10.10.1
# """


#re.sub()

# log_line = "Server web-01 handled 120 requests"

# cleaned_line = re.sub(r"\d+", "NUMBER", log_line)

# print(cleaned_line)


with open("application.log", "r", encoding="utf-8") as file:
    for line in file:
        match = re.search(r"ERROR", line)
        if match:
            print(line.strip())

            
