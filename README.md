Pokémon Details - Pikachu ⚡

A Python project that fetches and displays details of a Pokemon using the [PokéAPI](https://pokeapi.co/) directly in Google Colab.  
This example showcases Pikachu, the Electric-type Pokemon.

🚀 Live Demo (Google Colab)
🔗 [Open in Google Colab](https://colab.research.google.com/drive/1Q-yuRTK4YgYoPGeaEbhvBW-M5ASZrFGX?usp=sharing)

📌 Features
- Fetches Pokémon data from [PokéAPI](https://pokeapi.co/).
- Displays key information such as:
  - Pokémon Name
  - ID
  - Type(s)
  - Abilities
  - Base Stats
  - Sprite Image

🧩 Example Output (Pikachu)
Name:Pikachu  
ID:25  
Type:Electric ⚡  
Abilities:Static, Lightning Rod  
Base Stats:
- HP: 35  
- Attack: 55  
- Defense: 40  
- Special Attack: 50  
- Special Defense: 50  
- Speed: 90  

![Pikachu Sprite]([https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png](https://i.pinimg.com/736x/bf/95/34/bf953419d76bf747cba69b55e6e03957.jpg))


🛠️ Tech Stack
- Python 3
- Google Colab (cloud environment, no setup required)
- Requests for API calls
- JSON for parsing Pokémon data



📂 Project Setup
1. Open the Colab link above.  
2. Run all cells to fetch and display Pokémon details.  

Example code used:
import requests

Fetch Pikachu data from PokeAPI
import requests
pokemon_name = input("Enter the name of a Pokémon: ").strip().lower()
url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"   
response = requests.get(url))

Display details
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
    
📜 License
This project is licensed under the MIT License.
Pokémon and Pokémon character names are trademarks of Nintendo.

🙌 Acknowledgements
PokéAPI
for providing free Pokémon data.
Nintendo, Game Freak, and The Pokémon Company for creating Pokémon.
