import google.generativeai as genai
from models.schemas import PreguntaChat, ChatRequest

async def procesar_pregunta(pregunta_data: PreguntaChat):
    model = genai.GenerativeModel("models/gemini-1.5-flash")
    response = model.generate_content(pregunta_data.pregunta)
    return {"respuesta": response.text.strip()}

async def procesar_chat_continuo(data: ChatRequest):
    history = [{"role": msg.role, "parts": [msg.content]} for msg in data.historial]
    model = genai.GenerativeModel("models/gemini-1.5-flash")
    chat = model.start_chat(history=history)
    respuesta = chat.send_message(data.historial[-1].content)
    return {"respuesta": respuesta.text.strip()}