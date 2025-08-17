from pydantic import BaseModel
from typing import List, Literal

class PreguntaChat(BaseModel):
    pregunta: str

class Mensaje(BaseModel):
    role: Literal["user", "model"]  
    content: str

class ChatRequest(BaseModel):
    historial: List[Mensaje]
    
class UserCreate(BaseModel):
    username: str
    password: str
    nombre: str
    apellido: str
    correo: str
    celular: str
    
class UserOut(BaseModel):
    id: int
    username: str
    nombre: str
    apellido: str
    correo: str
    celular: str

    class Config:
        orm_mode = True
    

class Token(BaseModel):
    access_token: str
    token_type: str

class UserLogin(BaseModel):
    username: str
    password: str