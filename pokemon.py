import requests
pokemon_name = input("Enter the name of a Pokémon: ").strip().lower()
url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"   
response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    name = data['name']
    poke_id = data['id']
    height = data['height']
    weight = data['weight']
    types = [t['type']['name'] for t in data['types']]
    print(f"Name: {name}")
    print(f"ID: {poke_id}")
    print(f"Height: {height}")
    print(f"Weight: {weight}")
    print(f"Types: {', '.join(types)}")
else:
    print("Pokémon not found. Please check the name and try again.")# This script fetches and displays information about a Pokémon using the PokéAPI.
# It prompts the user for a Pokémon name, retrieves data from the API, and prints details such as ID, height, weight, and types.
