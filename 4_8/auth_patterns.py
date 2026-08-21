"""
Exercise: Auth Pattern Recognition (Python portion)
Module 4 — REST API Fundamentals
Lesson 7 — Practice Exercise
Estimated time: 20 minutes for this script

Complete starter.md first, then implement this script.
"""

import requests

# ============================================================
# EXPERIMENT 1: Unauthenticated request to a PROTECTED endpoint
# GET /user shows your own profile — requires a token.
# ============================================================
print("1. GET /user (protected — requires auth)")
# TODO: GET https://api.github.com/user WITHOUT any auth headers
response = requests.get("https://api.github.com/user")# created a GET request
# TODO: Print the status code (should be 401)
print(f"Status Code: {response.status_code}")# print status code
# TODO: Print the error message from the JSON response
print(f"Error Message: {response.text}") #print error message


# ============================================================
# EXPERIMENT 2: Unauthenticated request to a PUBLIC endpoint
# GET /users/octocat is public — works without auth
# ============================================================
print("\n2. GET /users/octocat (public — no auth needed)")
# TODO: GET https://api.github.com/users/octocat
response =requests.get("https://api.github.com/users/octocat") #created a GET request
# TODO: Print the status code (should be 200)
print(f"Status Code: {response.status_code}")
# TODO: Print login, name, public_repos
data = response.json()
print(f"Login: {data['login']} \nName: {data['name']} \nPublic_Repos: {data['public_repos']} \n")
# TODO: Print the X-RateLimit-Limit and X-RateLimit-Remaining headers
print(f"X-RateLimit-Limit,: {response.headers.get('X-RateLimit-Limit,','not specified')}")
print(f"X-RateLimit-Remaining: {response.headers.get('X-RateLimit-Remaining','not specified')}")

# ============================================================
# AUTH HEADER FACTORY
# ============================================================
def create_auth_headers(api_key: str, auth_type: str) -> dict:
    """
    Return the correct auth headers for a given auth type.

    Args:
        api_key: The token or key value
        auth_type: "bearer" → Authorization: Bearer <key>
                   "api-key" → X-API-Key: <key>

    Returns: headers dict ready for requests
    Raises: ValueError for unknown auth_type
    """
    # TODO: implement
    pass
    if auth_type == "bearer":
        return {"Authorization": f"Bearer {api_key}"}
    
    elif auth_type == "api-key":
        return {"X-API-Key": api_key}
    
    else:
        raise ValueError(f"Unknown auth type: {auth_type}")

# Test your factory:
print("\n3. Auth header factory demo")
# TODO: call create_auth_headers with "bearer" type and print the result
print(create_auth_headers("my-secret-token", "bearer"))
# TODO: call with "api-key" type and print
print(create_auth_headers("my-secret-key", "api-key"))
# TODO: call with an invalid type and show the ValueError is raised
try:
    print(create_auth_headers("my-key", "invalid"))
except ValueError as e:
    print(f"Caught ValueError: {e}")