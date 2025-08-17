from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from services.ocr_service import process_image_or_pdf
from auth.auth_dependencies import get_current_user, get_db
from models.user_models import User

router = APIRouter(prefix="/ocr", tags=["OCR"])

@router.post("/process-image/", summary="Procesar imagen o PDF con OCR")
async def process_image(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    Procesa una imagen o PDF usando OCR y guarda resultado en BD asociado al usuario autenticado.
    """
    return await process_image_or_pdf(file, db, user.id)
