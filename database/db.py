from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv
# Cargar variables de entorno
load_dotenv()

# Leer DATABASE_URL
DATABASE_URL = os.getenv("DATABASE_URL")
print("Cargando DATABASE_URL:", DATABASE_URL)  # 🧪 Debug temporal

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

