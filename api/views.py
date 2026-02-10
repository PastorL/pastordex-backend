from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import viewsets
from .models import Pokemon, Game, Type, Region
from .serializers import PokemonSerializer, GameSerializer, TypeSerializer, RegionSerializer

class PokemonViewSet(viewsets.ModelViewSet):
    queryset = Pokemon.objects.all().order_by('pokedex_number') 
    serializer_class = PokemonSerializer

class GameViewSet(viewsets.ModelViewSet):
    queryset = Game.objects.all()
    serializer_class = GameSerializer

class RegionViewSet(viewsets.ModelViewSet):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer

class TypeViewSet(viewsets.ModelViewSet):
    queryset = Type.objects.all()
    serializer_class = TypeSerializer

@api_view(['GET'])
def get_pokemons_by_region(request, region_id):
    pokemons = Pokemon.objects.filter(region_id=region_id).order_by('pokedex_number')
    serializer = PokemonSerializer(pokemons, many=True)
    return Response(serializer.data)