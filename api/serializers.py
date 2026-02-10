from rest_framework import serializers
from .models import Pokemon, Game, Type, Region

class GameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Game
        fields = ['id', 'name', 'image_url']

class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ['id', 'name']

class TypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Type
        fields = ['id', 'name', 'image_url']

class PokemonSerializer(serializers.ModelSerializer):
    types = TypeSerializer(many=True, read_only=True)
    games = GameSerializer(many=True, read_only=True)

    class Meta:
        model = Pokemon
        fields = '__all__'

    def update(self, instance, validated_data):
        games = self.initial_data.get('games')  # handle incoming IDs manually
        if games is not None:
            instance.games.set(games)
        return super().update(instance, validated_data)