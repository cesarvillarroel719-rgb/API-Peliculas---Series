# API-Peliculas---Series

Aplicación web y API REST desarrollada con **Django** y **Django REST Framework** para la gestión de un catálogo de películas y series, conectada a **MySQL** (`catalogo_db`), con autenticación y roles de usuario, desacoplamiento de credenciales mediante `.env` y documentación interactiva **OpenAPI** (`drf-yasg`).

## Stack Tecnológico y Dependencias Principales
- **Lenguaje:** Python 3.15
- **Framework Web y API:** Django `4.2.30`, Django REST Framework `3.15.2`
- **Base de Datos:** MySQL (`mysqlclient==2.3.0`)
- **Variables de Entorno:** `python-dotenv==1.2.4`
- **Documentación OpenAPI:** `drf-yasg==1.21.18` (Swagger UI y ReDoc)
- **Dependencias completas:** detalladas en `requirements.txt`

## Requisitos Previos
- Python 3.11 o superior
- MySQL Server en ejecución
- Git

## Instalación y Configuración del Entorno

1. **Clonar el repositorio y entrar al directorio:**
   ```bash
   git clone [https://github.com/cesarvillarroel719-rgb/API-Peliculas---Series.git](https://github.com/cesarvillarroel719-rgb/API-Peliculas---Series.git)
   cd API-Peliculas---Series
   ```

2. **Crear y activar el entorno virtual (Windows / PowerShell):**
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. **Instalar las dependencias del proyecto:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar las variables de entorno (`.env`):**
   Crea un archivo `.env` en la raíz del proyecto tomando como base `.env.example` y completa tus credenciales:
   ```env
   SECRET_KEY=clave-secreta
   DB_NAME=catalogo_db
   DB_USER=django_user
   DB_PASSWORD=password
   DB_HOST=127.0.0.1
   DB_PORT=3306
   DEBUG=True
   ```

5. **Preparar la base de datos y aplicar migraciones:**
   Verifica que la base de datos `catalogo_db` exista en MySQL (puedes apoyarte en `scripts.sql`) y ejecuta:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Ejecutar el servidor de desarrollo:**
   ```bash
   python manage.py runserver
   ```

## Rutas y Documentación Disponible
- **Panel de Administración:** `http://127.0.0.1:8000/admin/`
- **Documentación Swagger UI:** `http://127.0.0.1:8000/swagger/`
- **Documentación ReDoc:** `http://127.0.0.1:8000/redoc/`

## Estructura del Proyecto
- `config/`: configuración global del proyecto Django (`settings.py`, `urls.py`, `wsgi.py`).
- `catalogo/`: aplicación principal con modelos, vistas, formularios, serializadores, migraciones y plantillas.
- `.env.example`: plantilla de variables de entorno requeridas.
- `requirements.txt`: listado exacto de dependencias Python.
- `scripts.sql`: script de apoyo para la base de datos MySQL.