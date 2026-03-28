from requests import get
import json

URL = "https://pokeapi.co/api/v2/pokemon"

def lista_pokemon():
    response = get(URL).json()
    return response.get("results")


def consulta_pokemon(pokemon):
    lista_pokemon  = []
    for pokemon in pokemons:
        url_pokemon = pokemon.get("url")
        lista_pokemon.append(get(url_pokemon).json())
    
    return lista_pokemon


def formata_pokemons(resultados_pokemons):
    return [formata_pokemon(pokemon) for pokemon in resultados_pokemons]


def formata_pokemon(pokemon):
    return {
        'nome': pokemon.get('species').get('name'),
        'geracao': pokemon.get('past_stats')[0].get('generation').get('name'), 
        'habilidades': [habilidade.get('ability').get('name') for habilidade in pokemon.get('abilities')],
        'movimentos': [movimento.get('move').get('name') for movimento in pokemon.get('moves')]
    }


def salva_pokemons(pokemons):
    return json.dump(pokemons, open("pokemon.json", "+w"), indent=3)


if __name__ == "__main__":
    pokemons = lista_pokemon()
    resultados_pokemon = consulta_pokemon(pokemons)
    pokemons_formatados = formata_pokemons(resultados_pokemon)
    salva_pokemons(pokemons_formatados)
