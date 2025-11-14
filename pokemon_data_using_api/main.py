import requests

base_url = "https://pokeapi.co/api/v2/"


def get_pokemon_info(name):
    url = f"{base_url}pokemon/{name}"
    response = requests.get(url)
    
    if response.status_code == 200:
        pokemon_data = response.json()
        return pokemon_data
    else:
        print("Failed to retrive data {response.status_code}")


pokemon_name = input("Enter the name of the pokemon: ")
pokemon_info = get_pokemon_info(pokemon_name)

if pokemon_info:
    print(f"Name: {pokemon_info["name"]}")
    print(f"Id: {pokemon_info["id"]}")
    print(f"Height: {pokemon_info["height"]}")
    print(f"Weight: {pokemon_info["weight"]}")
    

     # Abilities (mark hidden abilities)
    abilities = [
        f"{a['ability']['name']} (Hidden)" if a['is_hidden'] else a['ability']['name']
        for a in pokemon_info.get('abilities', [])
    ]
    print(f"Abilities: {', '.join(abilities)}")
    
    # Forms
    forms = [f['name'] for f in pokemon_info.get('forms', [])]
    print(f"Forms: {', '.join(forms)}")