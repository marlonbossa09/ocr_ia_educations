from database.db import Base, engine
from models.user_models import User  # Asegúrate de importar todos los modelos necesarios

print("Creando tablas en la base de datos...")
Base.metadata.create_all(bind=engine)
print("✅ ¡Tablas creadas con éxito!")
