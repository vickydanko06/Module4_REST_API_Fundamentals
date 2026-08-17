"""
Exercise: API Explorer
Module 4 — REST API Fundamentals
Lesson 1 — Practice Exercise
Estimated time: 30 minutes

Objective: Make your first real API calls using the requests library.

Before you start:
    Make sure your virtual environment is active:
        source venv/bin/activate   # Mac/Linux
        venv\\Scripts\\activate     # Windows
    And requests is installed:
        pip install -r requirements.txt

API: JSONPlaceholder — https://jsonplaceholder.typicode.com
No authentication required. It's a free, fake REST API for testing.
"""

import requests
# Make sure you've activated your virtual environment and installed requirements.txt

BASE_URL = "https://jsonplaceholder.typicode.com"

# ============================================================
# TASK 1: GET all users
# GET requests retrieve data from the server — no body needed.
# ============================================================
# TODO: Make a GET request to BASE_URL + "/users"
# TODO: Print the status code
# TODO: Print the total number of users (len of the JSON response)
# TODO: For each user, print their name and email

print("TASK 1: All Users")
print("-" * 40)
# Your code here
all_users = requests.get("https://jsonplaceholder.typicode.com/users")#get request to the website
print(f"Status Code: {all_users.status_code}") #allows the status code
users = all_users.json() #saves response
print(f"Total Number of Users: {len(users)}") #prints data of the response
for user in users[0:len(users)]:
    print(f"{user['name']} - {user['email']}\n")

# ============================================================
# TASK 2: GET posts by user #3
# Query parameters (?key=value) filter the results server-side.
# ============================================================
# TODO: Make a GET request to /posts with params={"userId": 3}
# TODO: Print the status code and number of posts found
# TODO: Print the title of the first 3 posts

print("\nTASK 2: Posts by User #3")
print("-" * 40)
# Your code here
user_3 = requests.get("https://jsonplaceholder.typicode.com/posts",params = {"userId":3})#get request to the website/posts
print(f"Status Code: {user_3.status_code}") #allows the status code
posts = user_3.json() #saves response
print(f"Total Number of Posts: {len(posts)}") #prints data of the responsesd
print(f"\nUser 3 has first 3 posts")
for post in posts[:3]:
    print(f"  {post['title'][:50]}")
# ============================================================
# TASK 3: GET comments on post #1 (nested resource)
# /posts/1/comments means "comments belonging to post 1"
# ============================================================
# TODO: Make a GET request to /posts/1/comments
# TODO: Print the status code and number of comments
# TODO: Print the email and first 60 chars of body for the first 2 comments

print("\nTASK 3: Comments on Post #1")
print("-" * 40)
# Your code here
comments = requests.get("https://jsonplaceholder.typicode.com/posts/1/comments")#goes to post 1 comments
print(f"Status Code: {comments.status_code}") #allows the status code
comments = comments.json() #saves response
print(f"Total Number of Comments: {len(comments)}") #prints data of the responsesd
print(f"\nEmail and body of the first 2 comments")
for comment in comments[:2]:
    print(f"Email: {comment['email']} - Body: {comment['body'][:60]}")
# ============================================================
# TASK 4: POST a new post
# POST creates a new resource. Send data in the json= parameter.
# JSONPlaceholder simulates this — returns a realistic response but doesn't persist.
# ============================================================
# TODO: Make a POST request to /posts with json={...}
# Include: title, body, userId (use 1)
# TODO: Print the status code (should be 201 Created)
# TODO: Print the id and title of the created post

print("\nTASK 4: Create a New Post (POST)")
print("-" * 40)
# Your code here
new_post = {
    "title": "Vickys First Post",
    "body": "This was created by sending a POST request!",
    "userId": 1,
}
response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=new_post
)
print(f"\nCreate Status: {response.status_code}")
created = response.json()
print(f"Created post with id: {created['id']}")
print(f"Title: {created['title']}")
# Expected output example:
# TASK 1: All Users
# ----------------------------------------
# Status: 200
# Users found: 10
# Leanne Graham           Sincere@april.biz
# ...