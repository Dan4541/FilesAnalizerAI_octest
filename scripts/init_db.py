"""
Script para inicializar la base de datos con usuarios de prueba.
Ejecutar: python scripts/init_db.py
"""
import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.append(str(Path(__file__).parent.parent))

from app.core.database import SessionLocal, engine, Base
from app.models.user import User
from app.core.security import get_password_hash


def init_db():
    """Inicializa la base de datos con datos de prueba."""

    # Crear todas las tablas
    print("Creando tablas en la base de datos...")
    Base.metadata.create_all(bind=engine)

    # Crear sesión
    db = SessionLocal()

    try:
        # Verificar si ya existen usuarios
        existing_users = db.query(User).count()

        if existing_users > 0:
            print(f"La base de datos ya contiene {existing_users} usuario(s).")
            response = input("¿Desea agregar usuarios de prueba de todas formas? (s/n): ")
            if response.lower() != 's':
                print("Operación cancelada.")
                return

        # Crear usuarios de prueba
        test_users = [
            {
                "id_usuario": "admin",
                "rol": "admin",
                "password": "admin123"
            },
            {
                "id_usuario": "user001",
                "rol": "user",
                "password": "user123"
            },
            {
                "id_usuario": "analyst",
                "rol": "analyst",
                "password": "analyst123"
            }
        ]

        for user_data in test_users:
            # Verificar si el usuario ya existe
            existing = db.query(User).filter(
                User.id_usuario == user_data["id_usuario"]
            ).first()

            if existing:
                print(f"Usuario '{user_data['id_usuario']}' ya existe. Omitiendo...")
                continue

            # Crear usuario
            user = User(
                id_usuario=user_data["id_usuario"],
                rol=user_data["rol"],
                password_hash=get_password_hash(user_data["password"]),
                is_active=True
            )

            db.add(user)
            print(f"Usuario creado: {user_data['id_usuario']} (rol: {user_data['rol']})")

        # Guardar cambios
        db.commit()
        print("\n✅ Base de datos inicializada correctamente!")
        print("\nUsuarios de prueba:")
        print("-------------------")
        for user_data in test_users:
            print(f"Username: {user_data['id_usuario']}")
            print(f"Password: {user_data['password']}")
            print(f"Rol: {user_data['rol']}")
            print("-------------------")

    except Exception as e:
        print(f"❌ Error al inicializar la base de datos: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    init_db()