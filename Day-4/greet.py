# import sys

# if len(sys.argv)<2:
#     print("Please provide a name")

# else:
#     name = sys.argv[1]
#     print(f"Hello ,{name}")

# # ["python", "greet", "gopal"]->subprocess->[command, args]
#     #0              1
# # ["python greet.py","ARG"]


import argparse

# parser = argparse.ArgumentParser(description="A simple greeting program")   #create the parser
# #required
# parser.add_argument("--name", required=True)   #tells to accep --name
# #optional
# # parser.add_argument("--environment", default="Dev")

# #restict allowed values
# #[prod, UAT, dev]
# parser.add_argument("--environment", required=True, choices=["dev", "uat", "prod"])
# args = parser.parse_args()    #read the value provided in terminal
# #{"name":"VALUE"}
# print(f"Hello, {args.name}")
# print(f"Hello, {args.environment}")



parser = argparse.ArgumentParser(description="Application status tool")

parser.add_argument(
    "--verbose",
    action="store_true",
    help="Show detailed information"
    )

args = parser.parse_args()

if args.verbose:
    print("enabled")
else:
    print("disabled")