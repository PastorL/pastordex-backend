from api.models import Game, Pokemon, Type, PokemonType, Region, Capture
import requests



def run():
    for i in range(906, 1026): 
        try:
            pokemon = Pokemon.objects.get(pokedex_number=i)
        except Pokemon.DoesNotExist:
            print(f"Pokémon {i} not found in DB")
            continue
        
        try:
            game = Game.objects.get(id=9)
        except game.DoesNotExist:
            print(f"Type '{game.name}' not found for Pokémon {pokemon.name}")
            continue

        Capture.objects.create(pokemon=pokemon, game=game)
        print(f"Linked {pokemon.name} → {game.name}")