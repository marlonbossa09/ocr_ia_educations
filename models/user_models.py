from sqlalchemy import Column, Integer, String
from database.db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)  # usado para login
    hashed_password = Column(String)
    nombre = Column(String)
    apellido = Column(String)
    correo = Column(String, unique=True, index=True)
    celular = Column(String)