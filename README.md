# PastorDex Backend

API REST basada en Django para gestionar un Pokédex personalizado llamado **PastorDex**. Incluye gestión de Pokémon, capturados, shinys, regiones, tipos y juegos.

## Requisitos Previos

- **Python 3.11+** ([descargar](https://www.python.org/downloads/))
- **PostgreSQL 12+** (opcional; usa SQLite por defecto)
- **pip** (incluido en Python)

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/pastordex-backend.git
cd pastordex-backend/backend
```

### 2. Crear entorno virtual

```bash
# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# Linux/macOS
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Copia `.env.example` a `.env` y ajusta los valores:

```bash
cp .env.example .env
```

Luego edita `.env` con tus credenciales:

```env
# Django Secret Key (genera una nueva en producción)
SECRET_KEY=tu-clave-secreta-segura

# Base de datos (SQLite por defecto, cambia a PostgreSQL si lo prefieres)
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3

# O para PostgreSQL:
# DB_ENGINE=django.db.backends.postgresql
# DB_NAME=pastordex
# DB_USER=postgres
# DB_PASSWORD=tu-contraseña
# DB_HOST=localhost
# DB_PORT=5432

# Django
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

### 5. Aplicar migraciones

```bash
python manage.py migrate
```

### 6. Crear superusuario (opcional)

```bash
python manage.py createsuperuser
```

### 7. Ejecutar servidor de desarrollo

```bash
python manage.py runserver 8000
```

El servidor estará disponible en `http://localhost:8000`.
API admin en `http://localhost:8000/admin/`.

## Estructura del Proyecto

```
backend/
├── api/                      # Aplicación principal de API
│   ├── migrations/           # Migraciones de base de datos
│   ├── models.py             # Modelos (Pokémon, Game, Type, etc.)
│   ├── serializers.py        # Serializadores DRF
│   ├── views.py              # ViewSets y vistas
│   ├── urls.py               # Rutas de API
│   └── scripts/
│       └── populate.py       # Script para popular la BD
├── backend/                  # Configuración Django
│   ├── settings.py           # Configuración (lee variables de entorno)
│   ├── urls.py               # URLs principales
│   └── wsgi.py               # WSGI para producción
├── manage.py                 # Utilidad de Django
├── requirements.txt          # Dependencias Python
├── .env.example              # Template de variables de entorno
└── .gitignore                # Archivos ignorados en git
```

## Endpoints Principales

- `GET /api/regions/` - Listar todas las regiones
- `GET /api/pokemons/region/{id}/` - Pokémon por región
- `GET /api/pokemon/{id}/` - Detalle de un Pokémon
- `PATCH /api/pokemon/{id}/` - Actualizar Pokémon (capturado, shiny, juegos)
- `GET /api/games/` - Listar juegos
- `GET /api/types/` - Listar tipos

## Seguridad

⚠️ **Importante para Producción:**

1. Genera una nueva `SECRET_KEY`:
   ```python
   from django.core.management.utils import get_random_secret_key
   print(get_random_secret_key())
   ```

2. Asegúrate de que `DEBUG=False` en `.env`.

3. Configura `ALLOWED_HOSTS` con tus dominios reales.

4. Usa HTTPS en producción.

5. Protege tu `.env` — nunca lo commits ni lo publiques.

## Desarrollo

### Ejecutar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### Popular base de datos (ejemplo)

```bash
python manage.py shell
>>> from api.scripts.populate import run
>>> run()
```

### Ejecutar tests

```bash
python manage.py test
```

## Deployment

Para desplegar en producción (Heroku, Railway, etc.):

1. Instala `gunicorn`: `pip install gunicorn`
2. Configura variables de entorno en tu plataforma de hosting.
3. Ejecuta: `gunicorn backend.wsgi:application`

## Licencia

Este proyecto está bajo licencia [MIT](LICENSE).

## Contribuir

¡Las contribuciones son bienvenidas! Por favor:

1. Fork el repositorio.
2. Crea una rama (`git checkout -b feature/mi-feature`).
3. Haz commit (`git commit -am 'Add mi-feature'`).
4. Push a la rama (`git push origin feature/mi-feature`).
5. Abre un Pull Request.

## Soporte

¿Preguntas o problemas? Abre un [issue](https://github.com/tu-usuario/pastordex-backend/issues).
