from models.user_models import User
from models.schemas import UserCreate
from sqlalchemy.orm import Session
from auth.auth_utils import hash_password, verify_password, create_access_token

def create_user(db: Session, user_data: UserCreate):
    hashed = hash_password(user_data.password)
    user = User(
        username=user_data.username,
        hashed_password=hashed,
        nombre=user_data.nombre,
        apellido=user_data.apellido,
        correo=user_data.correo,
        celular=user_data.celular
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user

def login_user(db: Session, username: str, password: str):
    user = authenticate_user(db, username, password)
    if not user:
        return None
    token = create_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}
