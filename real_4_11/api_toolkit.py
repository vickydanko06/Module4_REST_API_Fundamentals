"""
Exercise: Build Your API Testing Toolkit (Python portion)
Module 4 — REST API Fundamentals
Lesson 10 — Practice Exercise
Estimated time: 40 minutes

Objective: Build a reusable API client class following the base class + subclass pattern.
"""

import requests


# ============================================================
# TODO: Implement the APIClient base class
# It should:
# - Accept base_url and optional default_headers in __init__
# - Use requests.Session() for connection reuse
# - Have get(), post(), patch(), delete() methods
# - Each method should prepend base_url to the path
# - Each method should call response.raise_for_status()
# ============================================================
class APIClient:
    """Base class for API clients. Extend this for each specific API."""

    def __init__(self, base_url: str, default_headers: dict = None):
        # TODO: implement
        pass
        self.base_url = base_url.rstrip("/")
        self.default_headers = default_headers or {}
        self.session = requests.Session()
        self.session.headers.update(self.default_headers)

    def _url(self, path: str) -> str:
        """Combine base_url with a path."""
        # TODO: implement
        pass
        return f"{self.base_url}/{path.lstrip('/')}"

    def get(self, path: str, **kwargs):
        # TODO: implement
        pass
        response = self.session.get(self._url(path), **kwargs)
        response.raise_for_status()
        return response

    def post(self, path: str, **kwargs):
        # TODO: implement
        pass
        response = self.session.post(self._url(path), **kwargs)
        response.raise_for_status()
        return response

    def patch(self, path: str, **kwargs):
        # TODO: implement
        pass
        response = self.session.patch(self._url(path), **kwargs)
        response.raise_for_status()
        return response

    def delete(self, path: str, **kwargs):
        # TODO: implement
        pass
        response = self.session.delete(self._url(path), **kwargs)
        response.raise_for_status()
        return response


# ============================================================
# TODO: Implement JSONPlaceholderClient extending APIClient
# ============================================================
class JSONPlaceholderClient(APIClient):
    """Client for https://jsonplaceholder.typicode.com"""

    def __init__(self):
        # TODO: call super().__init__ with the right base_url and headers
        pass
        super().__init__(
        base_url="https://jsonplaceholder.typicode.com",
        default_headers={"Content-Type": "application/json"}
        )

    def get_user(self, user_id: int) -> dict:
        """Fetch a single user by ID."""
        # TODO: implement
        pass
        response = self.get(f"/users/{user_id}")
        return response.json()

    def get_user_posts(self, user_id: int) -> list:
        """Fetch all posts for a specific user."""
        # TODO: implement
        pass
        response = self.get("/posts", params={"userId": user_id})
        return response.json()

    def create_post(self, user_id: int, title: str, body: str) -> dict:
        """Create a new post (simulated). Returns the created post dict."""
        # TODO: implement
        pass
        response = self.post(
        "/posts",
        json={
            "userId": user_id,
            "title": title,
            "body": body,
        }
    )
        return response.json()

    def search_posts(self, query: str) -> list:
        """
        Client-side filter: fetch all posts and return those whose title
        contains `query` (case-insensitive).
        """
        # TODO: implement
        pass
        response = self.get("/posts")
        posts = response.json()

        return [
        post for post in posts
        if query.lower() in post["title"].lower()
     ]


# ============================================================
# Demo (runs when you execute this file)
# ============================================================
if __name__ == "__main__":
    client = JSONPlaceholderClient()

    # TODO: Get user 5's profile and print name, email, city
    print("1. User 5 profile:")
    user = client.get_user(5)

    print(f"Name:  {user['name']}")
    print(f"Email: {user['email']}")
    print(f"City:  {user['address']['city']}")

    # TODO: Get user 5's posts and print count + first title
    print("\n2. User 5's posts:")
    posts = client.get_user_posts(5)

    print(f"Count: {len(posts)}")
    print(f"First title: {posts[0]['title']}")

    # TODO: Create a post and print its id and title
    print("\n3. Create a new post:")
    post = client.create_post(
        5,
        "My new post",
        "This is the body of my new post."
    )

    print(f"ID: {post['id']}")
    print(f"Title: {post['title']}")

    # TODO: Search posts for keyword "qui" and print count + first 3 titles
    print("\n4. Search posts for 'qui':")
    results = client.search_posts("qui")

    print(f"Count: {len(results)}")

    for post in results[:3]:
        print(f"Title: {post['title']}")



    # Expected output:
    # 1. User 5 profile:
    #    Name:  Chelsey Dietrich
    #    Email: Lucio_Hettinger@annie.ca
    #    City:  Roscoeview
    # ...