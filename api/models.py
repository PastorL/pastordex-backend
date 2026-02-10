from django.db import models

class Game(models.Model):
    id = models.IntegerField(primary_key=True, unique=True) 
    name = models.CharField(max_length=100)
    image_url = models.URLField(max_length=300)

    def __str__(self):
        return f"{self.id} - {self.name}"
    
class Region(models.Model):
    id = models.IntegerField(primary_key=True, unique=True) 
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.id} - {self.name}"
    
class Type(models.Model):
    id = models.IntegerField(primary_key=True, unique=True) 
    name = models.CharField(max_length=100)
    image_url = models.URLField(max_length=300)

    def __str__(self):
        return f"{self.id} - {self.name}"
    
class Pokemon(models.Model):
    id = models.IntegerField(primary_key=True, unique=True) 
    pokedex_number = models.IntegerField(unique=True)
    name = models.CharField(max_length=100)
    image_url = models.URLField(max_length=300)
    captured = models.BooleanField(default=False)
    shiny = models.BooleanField(default=False)
    shiny_image_url = models.URLField(max_length=300, blank=True, null=True)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='pokemons', null=True)
    games = models.ManyToManyField(Game, through='Capture')
    types = models.ManyToManyField(Type, through='PokemonType')

    def __str__(self):
        return f"{self.pokedex_number} - {self.name}"
    
class Capture(models.Model):
    pokemon = models.ForeignKey(Pokemon, on_delete=models.CASCADE)
    game = models.ForeignKey(Game, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.pokemon.name} in {self.game.name}"
    
class PokemonType(models.Model):
    pokemon = models.ForeignKey(Pokemon, on_delete=models.CASCADE)
    type = models.ForeignKey(Type, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.pokemon.name} in {self.type.name}"