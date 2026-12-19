# 22 - Python Requests Tutorial
# Corey Schafer's Python series
#
# requests lets Python make HTTP requests to websites and APIs.
# Install it in the terminal (not inside this file):
#     pip install requests
#
# Don't name your own script requests.py, or "import requests"
# will load your file instead of the library.

import requests


# 1. GET request
r = requests.get("https://xkcd.com/353/")

print("1.", r)               # <Response [200]>
# print(dir(r))              # all attributes and methods of the response
# help(r)                    # detailed version of dir()
print("1. HTML length:", len(r.text))   # r.text is the full HTML of the page


# 2. Download an image
# Images are binary, so use r.content and open the file in "wb" mode
r = requests.get("https://imgs.xkcd.com/comics/python.png")

with open("comic.png", "wb") as f:
    f.write(r.content)

# Text is saved in normal "w" mode
r = requests.get("https://xkcd.com/353/")

with open("comic.html", "w", encoding="utf-8") as f:
    f.write(r.text)


# 3. Status codes
# 200s success | 300s redirect | 400s client error | 500s server error
print("3.", r.status_code)   # 200
print("3.", r.ok)            # True for any code below 400
# print(r.headers)           # response headers


# 4. httpbin.org
# A free HTTP testing service made by Kenneth Reitz, who also made requests.
# It has test endpoints for methods, auth, status codes, cookies, redirects, etc.


# 5. POST data
payload = {"username": "raj", "password": "testing"}   # dummy values only
r = requests.post("https://httpbin.org/post", data=payload)

# print(r.text)              # raw reply, often JSON
print("5.", r.url)           # the URL we posted to
r_dict = r.json()            # JSON reply turned into a Python dictionary
print("5.", r_dict["form"])  # {'username': 'raj', 'password': 'testing'}

# requests.put() is used the same way as post()


# 6. Basic authentication
# In a browser, /basic-auth/corey/testing shows a sign-in box.
# With the right details it displays: {"authenticated": true, "user": "corey"}
r = requests.get(
    "https://httpbin.org/basic-auth/corey/testing",
    auth=("corey", "testing"),
)
print("6.", r)               # <Response [200]>
print("6.", r.text)

r = requests.get(
    "https://httpbin.org/basic-auth/corey/testing",
    auth=("corey", "wrong"),
)
print("6.", r)               # <Response [401]> (empty body)


# 7. Timeouts
# Without a timeout, a stuck server can make your program hang forever.
# /delay/<seconds> makes httpbin wait before replying.
r = requests.get("https://httpbin.org/delay/3", timeout=5)
print("7.", r)               # 200, reply arrived within 5 seconds

try:
    r = requests.get("https://httpbin.org/delay/10", timeout=3)
except requests.exceptions.Timeout:
    print("7. Server took too long to respond")   # ReadTimeout is caught here

# If an API is known to be slow, raise the timeout to match.


# Quick reference
# requests.get(url)               fetch a page or file
# requests.post(url, data=...)    send form data
# requests.put(url, data=...)     same usage as post
# r.text      body as text        r.content   body as bytes
# r.json()    JSON as a dict      r.status_code / r.ok
# r.headers   response headers
# auth=("user", "pass")           basic authentication
# timeout=3                       give up after 3 seconds
