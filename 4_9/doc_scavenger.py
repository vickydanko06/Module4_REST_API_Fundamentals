"""
Exercise: Documentation Scavenger Hunt (Python portion)
Module 4 — REST API Fundamentals
Lesson 8 — Practice Exercise
"""

import requests

print("Google's 3 Most-Starred Repos\n")

all_repos = []
page = 1

# Retrieve all repositories using pagination
while True:
    response = requests.get(
        "https://api.github.com/users/google/repos",
        params={"per_page": 100, "page": page},
        headers={"Accept": "application/vnd.github+json"},
        timeout=10
    )

    # Handle rate limiting
    if response.status_code in (403, 429):
        print("Access forbidden or rate limit exceeded.")
        print(f"Remaining: {response.headers.get('X-RateLimit-Remaining', 'N/A')}")
        exit()

    # Handle other HTTP errors
    response.raise_for_status()

    repos = response.json()

    # Stop when no repositories remain
    if not repos:
        break

    all_repos.extend(repos)

    # Stop if there is no next page
    if "next" not in response.links:
        break

    page += 1

# Sort repositories by star count
all_repos.sort(
    key=lambda repo: repo["stargazers_count"],
    reverse=True
)

# Select the top three repositories
top_repos = all_repos[:3]

print(f"Total repositories retrieved: {len(all_repos)}")
print(f"Showing {len(top_repos)} repos\n")

# Display repository information
for repo in top_repos:
    description = repo.get("description") or "(no description)"

    print(f"  {repo['name']}")
    print(f"    Description: {description}")
    print(f"    Stars: {repo['stargazers_count']:,}")
    print(f"    Language: {repo['language']}")
    print()

# Display rate limit information
print("Rate Limit")
print(f"Limit: {response.headers.get('X-RateLimit-Limit', 'N/A')}")
print(f"Remaining: {response.headers.get('X-RateLimit-Remaining', 'N/A')}")