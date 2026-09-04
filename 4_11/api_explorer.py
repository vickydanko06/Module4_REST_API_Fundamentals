"""
Module 4 Project — Part 1: API Exploration
Explore 3 public APIs and document what you find.

Instructions:
- Fill in each TODO section
- Run the script to verify your code works
- Document your findings in comments and print statements
"""

import requests

BASE_URLS = {
    "jsonplaceholder": "https://jsonplaceholder.typicode.com",
    "pokeapi": "https://pokeapi.co/api/v2",
}

# ============================================================
# API 1: JSONPlaceholder
# Documentation: https://jsonplaceholder.typicode.com/guide/
# ============================================================

def explore_jsonplaceholder():
    print("\n=== API 1: JSONPlaceholder ===")

    # TODO 1: GET all users
    # Endpoint: GET /users
    # Print each user's name and email
    # Expected: 200 OK, list of 10 users
    print("Part 1")
    response = requests.get("https://jsonplaceholder.typicode.com/users") #creates the endpoint for user request
    repo = response.json()
    for user in repo:
        print(f"Name: {user['name']}, Email: {user['email']}")#prints each user and email
    print("---Details---")# details like the url the method, the headers and body info
    print(f"Method: {response.request.method}")
    print(f"URL:    {response.request.url}")
    print(f"Status Code   {response.status_code} ({response.reason})")
    print(f"Content-Type: {response.headers.get('Content-Type')}")
    print(f"\nRequest Headers:")
    for key, value in response.request.headers.items():
        print(f"  {key}: {value}")
    print(f"\nRequest Body: {response.request.body}")
    print("===========================================================")
    print("Part 2")
    # TODO 2: GET posts by a specific user
    # Endpoint: GET /posts?userId=<number>
    # Print the count and first post title
    response = requests.get("https://jsonplaceholder.typicode.com/posts?userId=3") #creates the end point
    posts = response.json()
    print(f"Count: {len(posts)}") #prints count
    print(f"First Title: {posts[0]['title']}")#prints title
    print("---Details---")# details like the url the method, the headers and body info
    print(f"Method: {response.request.method}")
    print(f"URL:    {response.request.url}")
    print(f"Status Code   {response.status_code} ({response.reason})")
    print(f"Content-Type: {response.headers.get('Content-Type')}")
    print(f"\nRequest Headers:")
    for key, value in response.request.headers.items():
        print(f"  {key}: {value}")
    print(f"\nRequest Body: {response.request.body}")
    print("===========================================================")
    print("Part 3")
    # TODO 3: POST a new post
    # Endpoint: POST /posts
    # Body: {"title": "...", "body": "...", "userId": 1}
    # Print the status code and returned id
    response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json={"title": "Vickys Chapter 4 Projet", "body": "Testing my Chapter 4 project", "userId": 1})#creates the post
    print(f"Status Code   {response.status_code} ({response.reason})")
    data = response.json()#prints status code 201 create
    print(f"Returned ID: {data['id']}") # returned id

    print("---Details---")# details like the url the method, the headers and body info
    print(f"Method: {response.request.method}")
    print(f"URL:    {response.request.url}")
    print(f"Status Code   {response.status_code} ({response.reason})")
    print(f"Content-Type: {response.headers.get('Content-Type')}")
    print(f"\nRequest Headers:")
    for key, value in response.request.headers.items():
        print(f"  {key}: {value}")
    print(f"\nRequest Body: {response.request.body}")

# ============================================================
# API 2: PokeAPI
# Documentation: https://pokeapi.co/docs/v2
# ============================================================

def explore_pokeapi():
    print("\n=== API 2: PokeAPI ===")

    # TODO 4: GET a specific Pokémon (try ID 1 = Bulbasaur, or 25 = Pikachu)
    # Endpoint: GET /pokemon/<id>
    # Print: name, height, weight, list of abilities
    print("Part 1")
    response = requests.get("https://pokeapi.co/api/v2/pokemon/25")#creates the endpoint
    poke = response.json()
    print(f"Name: {poke['name']},\nHeight: {poke['height']}, \nWeight: {poke['weight']}, \nList of abilities: {poke['abilities']}")
    print("---Details---")# details like the url the method, the headers and body info
    print(f"Method: {response.request.method}")
    print(f"URL:    {response.request.url}")
    print(f"Status Code   {response.status_code} ({response.reason})")
    print(f"Content-Type: {response.headers.get('Content-Type')}")
    print(f"\nRequest Headers:")
    for key, value in response.request.headers.items():
        print(f"  {key}: {value}")
    print(f"\nRequest Body: {response.request.body}")
    print("===========================================================")
    print("Part 1")
    # TODO 5: Follow the first type URL from the Pokémon response
    # The URL is at pokemon["types"][0]["type"]["url"]
    # Print: type name, first 5 Pokémon of that type
    type_url = poke["types"][0]["type"]["url"]#finds the type

    type_response = requests.get(type_url)
    type_data = type_response.json()

    print(f"Type: {type_data['name']}")#prints type name

    print("First 5 Pokémon:")#lists the first 5 types 
    for item in type_data["pokemon"][:5]:
        print(item["pokemon"]["name"])
    print("===========================================================")
    print("Part 3")
    # TODO 6: Document the response structure in a comment below:
    # Top-level keys in the /pokemon response:
    # ...
    """Print(poke.keys()) lists out all fo the keys for the responses. Below are:
    id
    name
    base_experience
    height
    is_default
    order
    weight
    abilities
    past_abilities
    forms
    game_indices
    held_items
    location_area_encounters
    moves
    species
    sprites
    cries
    stats
    past_stats
    types
    past_types
    """
    print(poke.keys())


# ============================================================
# Run all explorations
# ============================================================

if __name__ == "__main__":
    explore_jsonplaceholder()
    explore_pokeapi()
    print("\n=== Exploration complete! ===")