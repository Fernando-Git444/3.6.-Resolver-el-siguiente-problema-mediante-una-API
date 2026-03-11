from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# --- CONFIGURACIÓN ---
# Credenciales confirmadas por el usuario
USUARIO = 'root'
PASSWORD = 'MyDataBase_2025#Fer$'
HOST = 'localhost'
DB_NAME = 'estudiantes_db'

app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+mysqlconnector://{USUARIO}:{PASSWORD}@{HOST}/{DB_NAME}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- MODELO ---
class Estudiante(db.Model):
    __tablename__ = 'estudiantes'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    carrera = db.Column(db.String(100), nullable=False)
    semestre = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "carrera": self.carrera,
            "semestre": self.semestre
        }

# --- INICIALIZACIÓN ---
def inicializar_db():
    with app.app_context():
        try:
            db.create_all()
            print("\n" + "*"*50)
            print("SISTEMA LISTO: Conexión establecida y tablas verificadas.")
            print("*"*50 + "\n")
        except Exception as e:
            print("\n" + "!"*50)
            print("ERROR CRÍTICO DE CONEXIÓN")
            print("!"*50)
            print(f"Detalle: {e}")
            print("\nPasos a seguir:")
            print(f"1. Asegúrate de que MySQL esté corriendo.")
            print(f"2. Crea la base de datos si no existe: CREATE DATABASE {DB_NAME};")
            print("!"*50 + "\n")

# --- ENDPOINTS ---

@app.route('/estudiantes', methods=['POST'])
def agregar_estudiante():
    try:
        data = request.get_json()
        if not data or not all(k in data for k in ('nombre', 'carrera', 'semestre')):
            return jsonify({"error": "Faltan campos obligatorios"}), 400
        
        nuevo = Estudiante(
            nombre=data['nombre'],
            carrera=data['carrera'],
            semestre=data['semestre']
        )
        db.session.add(nuevo)
        db.session.commit()
        return jsonify(nuevo.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@app.route('/estudiantes', methods=['GET'])
def listar_estudiantes():
    try:
        estudiantes = Estudiante.query.all()
        return jsonify([e.to_dict() for e in estudiantes]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/estudiantes/<int:id>', methods=['GET'])
def obtener_estudiante(id):
    estudiante = Estudiante.query.get_or_404(id)
    return jsonify(estudiante.to_dict()), 200

@app.route('/estudiantes/<int:id>', methods=['PUT'])
def actualizar_estudiante(id):
    try:
        estudiante = Estudiante.query.get_or_404(id)
        data = request.get_json()
        
        if 'nombre' in data: estudiante.nombre = data['nombre']
        if 'carrera' in data: estudiante.carrera = data['carrera']
        if 'semestre' in data: estudiante.semestre = data['semestre']
        
        db.session.commit()
        return jsonify(estudiante.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@app.route('/estudiantes/<int:id>', methods=['DELETE'])
def eliminar_estudiante(id):
    try:
        estudiante = Estudiante.query.get_or_404(id)
        db.session.delete(estudiante)
        db.session.commit()
        return jsonify({"mensaje": "Estudiante eliminado con éxito"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    inicializar_db()
    app.run(debug=True)
