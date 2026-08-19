"""
Exercise: Status Code Detective
Module 4 — REST API Fundamentals
Lesson 4 — Practice Exercise
Estimated time: 25 minutes

Objective: Observe real HTTP status codes by triggering each one intentionally.

Status code families:
  2xx — Success    (200 OK, 201 Created, 204 No Content)
  4xx — Client Error (400 Bad Request, 401 Unauthorized, 404 Not Found)
  5xx — Server Error (500 Internal Server Error)
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# ============================================================
# BONUS: Write a reusable report() function first
# It should: make a request, determine the status category, return a report dict
# ============================================================
# TODO: Implement report(method, url, **kwargs) → dict
# The dict should have: method, url, status, category (2xx/4xx/5xx), description
def report(method, url, **kwargs):
    """Make a request and return a formatted report."""
    # TODO: implement
    pass

    response = requests.request(method, url, **kwargs)
    
    status = response.status_code
    
    if 200 <= status < 300: # codes for success
        category = "2xx"
        description = "Success"
    elif 400 <= status < 500: # codes for client error
        category = "4xx"
        description = "Client Error"
    elif 500 <= status < 600: #codes for server error
        category = "5xx"
        description = "Server Error" 
    else:
        category = "Other"
        description = "Other HTTP status" #codes for other errors
    
    return {
        "method": method.upper(),
        "url": url,
        "status": status,
        "category": category,
        "description": description
    }

def print_report(r):
    """Print a formatted report dict."""
    # TODO: implement
    pass
    print(f"Method: {r['method']}")#prints the method
    print(f"URL: {r['url']}") #prints the url
    print(f"Status: {r['status']}") #prints the status code
    print(f"Category: {r['category']}") #prints the right category
    print(f"Description: {r['description']}") #prints the right category description
# ============================================================
# Make 6 requests and report each
# ============================================================

print("Status Code Detective\n")

# 1. Successful GET (200)
print("1. Successful GET /posts/1")
# TODO: call report() and print_report()
r = report("GET", f"{BASE_URL}/posts/1")
print_report(r)
# 2. Nonexistent resource (404)
print("\n2. GET /posts/99999 (nonexistent)")
# TODO
r = report("GET", f"{BASE_URL}/posts/99999")
print_report(r)
# 3. POST with valid data (201)
print("\n3. POST /posts with valid data")
# TODO
new_post = {"title": "Hello World", "body": "This is my new post", "userId": 1}
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post)
r = report("POST", f"{BASE_URL}/posts")
print_report(r)

# 4. DELETE (200)
print("\n4. DELETE /posts/1")
# TODO
response = requests.delete(f"https://jsonplaceholder.typicode.com//posts/1")
r = report("DELETE", f"{BASE_URL}/posts/1")
print_report(r)

# 5. Invalid endpoint (404)
print("\n5. GET /invalidendpoint")
# TODO

response = requests.get("https://jsonplaceholder.typicode.com/invalidendpoint")
r = report("GET", f"{BASE_URL}/invalidendpoint")
print_report(r)

# 6. Nested resource (200)
print("\n6. GET /users/1/todos")
# TODO
response = requests.get("https://jsonplaceholder.typicode.com/users/1/todos")
r = report("GET", f"{BASE_URL}/users/1/todos")
print_report(r)
# Expected output example:
#   GET    https://jsonplaceholder.typicode.com/posts/1
#          200  ✅ Success
#          OK — request succeeded, resource returned