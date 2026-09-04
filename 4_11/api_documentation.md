============================================================
API DOCUMENTATION
API: JSONPlaceholder
Base URL:
https://jsonplaceholder.typicode.com

Authentication:
None required.

Endpoints tested:

GET /users
Description: Gets a collection of users.
Example response shape:
[
    {
        "id": 1,
        "name": "...",
        "email": "..."
    },
...
]
GET /posts?userId=3
Description: Gets posts filtered by user ID 3.
Example response shape:
[
    {
        "userId": 3,
        "id": 21,
        "title": "...",
        "body": "..."
    },
...
]
POST /posts
Description: Creates a new post.
Example response shape:
{
    "title": "...",
    "body": "...",
    "userId": 1,
    "id": 101
}
GET /users/1/posts
Description: Gets the posts belonging to user 1.
Example response shape:
[
{
    "userId": 1,
    "id": 1,
    "title": "...",
    "body": "..."
},
...
]
Rate limits:
No rate limit was observed during testing.
Something surprising:
JSONPlaceholder allows POST requests and returns a successful response with a new ID, but it is a fake/testing API, so the new post is not actually permanently saved.

============================================================
API: PokeAPI

Base URL:
https://pokeapi.co/api/v2

Authentication:
None required.

Endpoints tested:

GET /pokemon/25
Description: Gets information about Pikachu.
Example response shape:
{
    "id": 25,
    "name": "pikachu",
    "height": 4,
    "weight": 60,
    "abilities": [...],
    "types": [...]
}
GET /type/13/
Description: Gets information about the Electric Pokémon type.
This URL was followed from the type URL in the Pokémon response.
Example response shape:
{
    "id": 13,
    "name": "electric",
    "pokemon": [...]
}
Rate limits:
No rate limit was observed during testing.
Something surprising:
The Pokémon API response has many nested objects For example, getting an ability name requires navigating through multiple levels of the JSON response. I thought this made navigation a little more difficult because you have to make sure you know where the nesting is occuring 