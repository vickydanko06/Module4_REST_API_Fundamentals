"""
Exercise: Header Inspector
Module 4 — REST API Fundamentals
Lesson 6 — Practice Exercise
Estimated time: 30 minutes

Objective: Read and interpret HTTP response headers from real API calls.
Headers carry metadata about the request/response — they're the "envelope."
"""

import requests
import json

# ============================================================
# PART 1: Inspect headers from 3 endpoints
# ============================================================

endpoints = [
    ("https://jsonplaceholder.typicode.com/posts/1", "JSONPlaceholder /posts/1"),
    ("https://jsonplaceholder.typicode.com/users/1", "JSONPlaceholder /users/1"),
    ("https://httpbin.org/get",                       "httpbin /get"),
]

print("PART 1: Response header inspection\n")

for url, label in endpoints:
    print(f"  Endpoint: {label}")

    # TODO: Make a GET request to url (use timeout=10)
    response = requests.get(url, timeout=10) #made a GET request
    # TODO: Print the status code and total header count
    print(f"Status Code: {response.status_code}")#printed status code
    print(f"Total Header Count: {len(response.headers)}")#printed header count
    # TODO: Print Content-Type (why it matters: tells receiver how to parse body)
    print(f"Content-Type: {response.headers['Content-Type']}")#printed content type
    # TODO: Print Content-Length (or "Not specified" if missing)
    print(f"Content-Length: {response.headers.get('Content-Length', 'Not specified')}")#printed content length
    # TODO: Print any caching headers: Cache-Control, ETag, Last-Modified
    #checking for cache control, etag, and last modified for each url
    print(f"Cache-Control: {response.headers.get('Cache-control','not specified')}")
    print(f"ETag,: {response.headers.get('ETag,','not specified')}")
    print(f"Last-Modified: {response.headers.get('Last-Modified','not specified')}")
    # TODO: Print any rate-limiting headers: X-RateLimit-Limit, X-RateLimit-Remaining
    #checking for the rate lmit and limit remaining

    print(f"X-RateLimit-Limit,: {response.headers.get('X-RateLimit-Limit,','not specified')}")
    print(f"X-RateLimit-Remaining: {response.headers.get('X-RateLimit-Remaining','not specified')}")

    print()  # blank line between endpoints

# ============================================================
# PART 2: POST to httpbin.org with a custom header
# httpbin echoes back everything it received — great for testing
# ============================================================

print(f"\nPART 2: POST to httpbin.org with custom header\n")

# TODO: POST to "https://httpbin.org/post" with:
#   - json body: {"message": "Hello!", "exercise": "Header Inspector"}
#   - custom header: X-Student-Name with your name
#   - timeout=10
# TODO: Print the status code
# TODO: From the response JSON, print the json body that was echoed back
# TODO: Print our custom X-Student-Name header from the echoed headers

response = requests.post(
    "https://httpbin.org/post",
    json={"message": "Hello!", "exercise": "Header Inspector"}, headers = {"X-Student-Name": "Vicky"},timeout=10
)
print(f"Status Code: {response.status_code}")

data = response.json()
print(f"Body: {data['json']}")

print(f"Student Name: {data['headers']['X-Student-Name']}")
