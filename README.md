# Proyecto API de Estudiantes (Flask + MySQL)

Este proyecto es una API RESTful desarrollada con Flask y SQLAlchemy para la gestión de estudiantes en una base de datos MySQL.

## Requisitos Previos

- Python 3.x
- MySQL Server
- Entorno virtual configurado

## Instalación

1. Clona el repositorio.
2. Crea un entorno virtual: `python -m venv venv`.
3. Activa el entorno e instala dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Asegúrate de tener una base de datos llamada `estudiantes_db` en MySQL.

## Configuración de la Base de Datos

En `app.py`, ajusta las credenciales:
```python
USUARIO = 'tu_usuario'
PASSWORD = 'tu_password'
```

## Ejecución

```bash
python app.py
```

## Pruebas con Postman

### 1. Registrar Estudiante (POST)
- **URL**: `http://127.0.0.1:5000/estudiantes`
- **Body (JSON)**:
```json
{
    "nombre": "Juan Perez",
    "carrera": "Ingeniería",
    "semestre": 5
}
```

### 2. Listar Estudiantes (GET)
- **URL**: `http://127.0.0.1:5000/estudiantes`

### 3. Eliminar Estudiante (DELETE)
- **URL**: `http://127.0.0.1:5000/estudiantes/1`
