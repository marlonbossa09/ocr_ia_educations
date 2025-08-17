from fastapi import APIRouter, Depends
from models.schemas import PreguntaChat, ChatRequest
from services.chat_service import procesar_pregunta, procesar_chat_continuo
from auth.auth_dependencies import get_current_user
from models.user_models import User

router = APIRouter()

@router.get("/protegido/")
def ruta_segura(user: User = Depends(get_current_user)):
    return {"mensaje": f"Hola {user.username}, accediste a una ruta protegida"}

@router.post("/chat/")
async def chat_ia(
    pregunta_data: PreguntaChat,
    user: User = Depends(get_current_user)
):
    return await procesar_pregunta(pregunta_data)

@router.post("/chat-continuo/")
async def chat_continuo(
    data: ChatRequest,
    user: User = Depends(get_current_user)
):
    return await procesar_chat_continuo(data)
