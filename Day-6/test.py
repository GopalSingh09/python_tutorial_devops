import requests

"""
url: https://jsonplaceholder.typicode.com
"""


#Get

# url = "https://jsonplaceholder.typicode.com/posts/1"

# try:
    
#     res = requests.get(url=url, timeout=10)
#     #4XX and 5XX
#     res.raise_for_status()
#     data = res.json()
#     # res.txt()
#     print(f"status code : {res.status_code}")
#     print(f"post: {data}")
#     print(f"post tilte: {data["title"]}")


# except requests.exceptions.Timeout:
#     print("the request timed out")

# except requests.exceptions.RequestException as e:
#     print(f"API request failed: {e}")


#params
# url = "https://jsonplaceholder.typicode.com/posts?userId=3"

# url = "https://jsonplaceholder.typicode.com/posts"

# param = {"userId":1}


# try:    
#     res = requests.get(url=url, params = param, timeout=10)
#     #4XX and 5XX
#     res.raise_for_status()
#     data = res.json()
#     # res.txt()
#     print(f"number of posts: {len(data)}")
    
# except requests.exceptions.Timeout:
#     print("the request timed out")



# except requests.exceptions.RequestException as e:
#     print(f"API request failed: {e}")



#header

# url = "https://jsonplaceholder.typicode.com/posts/1"

# header = {
#     "Accept": "application/json"
# }

# try:
#     res = requests.get(url=url, headers=header, timeout=10)
#     res.raise_for_status()
#     data = res.json()
#     print(f"status code : {res.status_code}")
#     print(data)

# except requests.exceptions.Timeout:
#     print("the request timed out")

# except requests.exceptions.RequestException as e:
#     print(f"API request failed: {e}")



#post

# url = "https://jsonplaceholder.typicode.com/posts"

# payload = {
#     "title":"Python api practice",
#     "body":"XYZ",
#     "userId":100
# }

# try:
#     response = requests.post(url, json=payload ,timeout=10)
#     response.raise_for_status()
#     created_post = response.json()
#     print(f"status code : {response.status_code}")
#     print(f"Response = {created_post}")


# except requests.exceptions.Timeout:
#     print("the request timed out")

# except requests.exceptions.RequestException as e:
#     print(f"API request failed: {e}")



#common exceptions:

"""
1. requests.exceptions.Timeout
2. requests.exceptions.ConnectionError
3. requests.exceptions.HTTPError
4. requests.exceptions.requestException
"""


"""
Authorization: Bearer YOUR_TOKEN
"""
"""
API_TOKEN :  asdhaksjdnaskjd
"""
#env
# api_token = "PRACTICE_API_TOKEN"
# #env
# authorization_token = "Bearer 23=2jj3324joijdnjan"


# headers = {
#     "API_TOKEN" : api_token,
#     "Authorization" : authorization_token
# }



# url = "https://jsonplaceholder.typicode.com/posts/1"

# try:
#     res = requests.get(url, headers, timeout = 20)
#     print(res.json())


# except requests.exceptions.RequestException as e:
#     print(f"{e}")


# @APIView("GET")
# # func(request:dict):
# #     authorization_token = request.get("Authorization", "")
#     # if funct1_authorization(authorization_token):
#         page = request.get("page", None)

#         data = [[{}, {}], [{}, {}], [{}, {}]]
#         return data[page]
#     # else:
#     #     return {"status_code" :401, "message":"asdlknasldk"}


# requests.METHOD("url", params, headers, timout)


#FastAPI


"""
Platform: git pr-> review agent

requests-> fetch pr

pr->send agents

search->click->API
"""