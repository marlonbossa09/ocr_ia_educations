from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import ocr, chat
from dotenv import load_dotenv
import os
import google.generativeai as genai
from auth import auth_router

load_dotenv()
GOOGLE_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GOOGLE_API_KEY)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ocr.router)
app.include_router(chat.router)
app.include_router(auth_router.router, prefix="/auth")