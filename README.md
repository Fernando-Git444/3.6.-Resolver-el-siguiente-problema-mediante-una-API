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
<img width="400" height="400" alt="image" src="https://github.com/user-attachments/assets/8be86ee5-22f2-40aa-8f76-661d880b59e4" />


### 2. Listar Estudiantes (GET)
<img width="400" height="400" alt="image" src="https://github.com/user-attachments/assets/669a5e49-d4f7-418c-adfc-4b45f480517c" />


### 3. Eliminar Estudiante (DELETE)
<img width="400" height="400" alt="image" src="https://github.com/user-attachments/assets/4c24c927-1568-42c0-a1a7-779c01b4a49a" />

