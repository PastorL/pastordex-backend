from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PokemonViewSet, GameViewSet, TypeViewSet, RegionViewSet, get_pokemons_by_region

router = DefaultRouter()
router.register(r'pokemon', PokemonViewSet)
router.register(r'games', GameViewSet)
router.register(r'types', TypeViewSet)
router.register(r'regions', RegionViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('pokemons/region/<int:region_id>/', get_pokemons_by_region),
]