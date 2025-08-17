import cv2
import numpy as np
import pytesseract
from PIL import Image
import io
from PyPDF2 import PdfReader
from utils.helpers import limpiar_texto
from prompt_template import build_prompt
import google.generativeai as genai
from sqlalchemy.orm import Session


async def process_image_or_pdf(file, db: Session, user_id: int):
    content_type = file.content_type

    if content_type == 'application/pdf':
        pdf_bytes = await file.read()
        pdf = PdfReader(io.BytesIO(pdf_bytes))
        texto_total = "".join([page.extract_text() or "" for page in pdf.pages])

        texto_limpio = limpiar_texto(texto_total)
    else:
        image_bytes = await file.read()
        np_img = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(np_img, cv2.IMREAD_COLOR)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray, 140, 255, cv2.THRESH_BINARY)
        resized = cv2.resize(thresh, (int(thresh.shape[1]*1.5), int(thresh.shape[0]*1.5)), interpolation=cv2.INTER_LINEAR)
        pil_img = Image.fromarray(resized)
        text = pytesseract.image_to_string(pil_img, config='--oem 3 --psm 6')

        texto_limpio = limpiar_texto(text)

    prompt = build_prompt(texto_limpio)
    model = genai.GenerativeModel("models/gemini-1.5-flash")
    response = model.generate_content(prompt)
    return {"ocr_text": texto_limpio, "ia_response": response.text.replace("\n", " ").strip()}