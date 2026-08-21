"""
Exercise: Request Anatomy Lab
Module 4 — REST API Fundamentals
Lesson 5 — Practice Exercise
Estimated time: 35 minutes

Objective: Inspect the full anatomy of HTTP requests and responses.
Understanding this structure is essential for debugging API issues.
"""

import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"

def print_separator(title):
    """Print a section separator."""
    print(f"\n{'=' * 55}")
    print(f"  {title}")
    print('=' * 55)

# ============================================================
# TODO: Implement display_anatomy(response, label)
# It should print:
# --- REQUEST ---
#   Method + URL
#   Request headers (all of them)
#   Request body (if any), pretty-printed as JSON
# --- RESPONSE ---
#   Status code + reason
#   Elapsed time in ms
#   Key headers: Content-Type, Content-Length, ETag, Cache-Control
#   Response body (pretty-printed, truncated if > 500 chars)
# ============================================================
def display_anatomy(response, label):
    """Display the full anatomy of a request/response pair."""
    req = response.request

    print(f"\n--- REQUEST ---")
    # TODO: print method + URL
    print(f"Method: {req.method}")#this prints the method using the variable above
    print(f"URL: {req.url}")#this prints the URL using the variable above
    # TODO: print all request headers
    print(f"===All Headers===")
    for key, value in req.headers.items():#for loop that prints the headers
        print(f"  {key}: {value}")
    # TODO: print request body (if any)
    print(f"\nRequest Body: {req.body}")#prints anything that is in the body

    print(f"\n--- RESPONSE ---")
    # TODO: print status code + reason
    print(f"Status: {response.status_code} {response.reason}")#prints status and reason
    # TODO: print elapsed time in ms
    print(f"That's {response.elapsed.total_seconds() * 1000:.0f} milliseconds") #prints time elapsed in ms
    # TODO: print key response headers
    print(f"\nResponse Headers:")
    for key, value in response.headers.items():
        print(f"  {key}: {value}") # prints the response header
    # TODO: print response body (pretty-printed)
    print(f"\nResponse Body:")
    body = (json.dumps(response.json(), indent=2))
    print(body[:500]) #gives body of response with a 500 cap on characters

# ============================================================
# Make 3 requests and display their anatomy
# ============================================================

print_separator("REQUEST 1: GET /users/1")
# TODO: Make the request and call display_anatomy()
response = requests.get(
    "https://jsonplaceholder.typicode.com/users/1")
display_anatomy(response, "REQUEST 1: GET /users/1")#call for a get

print_separator("REQUEST 2: POST /posts")
# TODO: POST with json body {"title": "...", "body": "...", "userId": 1}
# TODO: call display_anatomy()
response2 = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json={"title": "Vicky Title", "body": "Testing out this post", "userId": 1})#call for a post
display_anatomy(response2,"REQUEST 2: POST /posts")
print_separator("REQUEST 3: PATCH /posts/1")
# TODO: PATCH with json body {"title": "Updated Title"}
# TODO: call display_anatomy()
partial_fix = {"title": "Updated Title"}
response3 = requests.patch(
    "https://jsonplaceholder.typicode.com/posts/1", json = partial_fix)
display_anatomy(response3,"REQUEST 3: PATCH /posts/1")#call for a patch