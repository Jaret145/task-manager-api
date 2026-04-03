# Flask Portfolio API

REST API senior con Flask, PostgreSQL y Redis. Configurado con Dev Containers para VS Code.

## Stack
- **Python 3.11** + Flask 3
- **PostgreSQL 16** (base de datos)
- **Redis 7** (caché)
- **SQLAlchemy 2** + Alembic (ORM + migraciones)
- **JWT** (autenticación)
- **Pydantic v2** (validación)

## Setup rapido

1. Instala la extension **Dev Containers** en VS Code
2. Abre el repo: `code .`
3. VS Code te pregunta → **Reopen in Container**
4. Espera el build (primera vez ~2 min)
5. Flask disponible en http://localhost:5000

## Comandos utiles (dentro del contenedor)
```bash
# Correr la app
flask --app src/app run --host=0.0.0.0 --port=5000 --debug

# Tests
pytest

# Migraciones
flask db init
flask db migrate -m "initial"
flask db upgrade
```
