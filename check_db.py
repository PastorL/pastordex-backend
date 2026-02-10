#!/usr/bin/env python
"""
Diagnostic script to test PostgreSQL connection
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.db import connection
from django.db.utils import OperationalError

print("=" * 60)
print("Database Connection Diagnostic")
print("=" * 60)

# Test connection
try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
    print("✅ DATABASE CONNECTION: SUCCESS")
    print(f"   Engine: {connection.settings_dict['ENGINE']}")
    print(f"   Database: {connection.settings_dict['NAME']}")
    print(f"   Host: {connection.settings_dict.get('HOST', 'N/A')}")
    print(f"   User: {connection.settings_dict.get('USER', 'N/A')}")
except OperationalError as e:
    print(f"❌ DATABASE CONNECTION: FAILED")
    print(f"   Error: {e}")
except Exception as e:
    print(f"❌ UNEXPECTED ERROR: {e}")

print("\n" + "=" * 60)
print("Checking Data in Database")
print("=" * 60)

try:
    from api.models import Region, Game, Pokemon, Type
    
    regions = Region.objects.count()
    games = Game.objects.count()
    pokemons = Pokemon.objects.count()
    types = Type.objects.count()
    
    print(f"Regions:  {regions}")
    print(f"Games:    {games}")
    print(f"Pokémon:  {pokemons}")
    print(f"Types:    {types}")
    
    if regions > 0:
        print("\n✅ Data found in database!")
    else:
        print("\n⚠️  No data found in database. Run populate script.")
        
except Exception as e:
    print(f"❌ Error reading data: {e}")

print("=" * 60)
