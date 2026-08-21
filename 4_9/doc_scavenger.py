"""
Exercise: Documentation Scavenger Hunt (Python portion)
Module 4 — REST API Fundamentals
Lesson 8 — Practice Exercise

Complete starter.md first, then implement this script using what you found.
"""

import requests

# Using the GitHub API endpoint you found in the docs:
# List Google's 3 most-starred public repos

# TODO: Build the URL and params based on what you found in the docs
# Endpoint: GET https://api.github.com/users/google/repos
# Params: sort by stars, descending, limit to 3

# TODO: Add the recommended Accept header from the docs

# TODO: Make the request with timeout=10

# TODO: Handle rate limiting (403 status) gracefully

# TODO: For each repo, print:
#   - Repository name
#   - Description (or "(no description)" if None)
#   - Star count (formatted with commas: f"{stars:,}")
#   - Primary language

# TODO: Print the rate limit info from response headers:
#   X-RateLimit-Limit, X-RateLimit-Remaining

print("Google's 3 Most-Starred Repos\n")
# Your code here
response = requests.get("https://api.github.com/users/google/repos", params = {"sort":"stars","direction":"desc","per_page":"3"}, headers = {"Accept": "application/vnd.github.v3+json"},timeout=10) #GET Request/URL built

if response.status_code == 403:
    print("Rate limit exceeded. Please try again later.")
    print(f"Remaining: {response.headers.get('X-RateLimit-Remaining', 'N/A')}")
    exit() #handling 403 error if needed

repos = response.json() #saving response
print(f"Showing {len(repos)} repos\n")
for repo in repos:#iterating through the repos
    print(f"  {repo['name']}")#print name
    print(f"    Description: {repo.get('description', 'No Description')}#print description")
    print(f"    Stars: {repo['stargazers_count']:,}")#print star count
    print(f"    Language: {repo['language']}")#print language
    print()
print("Rate Limit")
print(f"Limit:     {response.headers.get('X-RateLimit-Limit', 'N/A')}")#print rate limit 
print(f"Remaining: {response.headers.get('X-RateLimit-Remaining', 'N/A')}")#print remaining limit