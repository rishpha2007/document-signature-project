from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
import shutil
import fitz
from database import SessionLocal
from models import Document
from fastapi import Depends
from dependencies import get_current_user

router = APIRouter()

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    current_user: str = Depends(get_current_user)
):

    path = f"uploads/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    db = SessionLocal()

    new_doc = Document(
        user_id=1,
        filename=file.filename,
        filepath=path
    )

    db.add(new_doc)
    db.commit()

    return {
        "message": "Document Uploaded",
        "filename": file.filename
    }

# Analyze PDF
@router.post("/analyze")
async def analyze_pdf(file: UploadFile = File(...)):

    pdf_path = f"uploads/{file.filename}"

    with open(pdf_path, "wb") as f:
        f.write(await file.read())

    doc = fitz.open(pdf_path)

    return {
        "pages": len(doc)
    }


# Check Signature
@router.post("/check-signature")
async def check_signature(file: UploadFile = File(...)):

    pdf_path = f"uploads/{file.filename}"

    with open(pdf_path, "wb") as f:
        f.write(await file.read())

    pdf = fitz.open(pdf_path)

    image_count = 0

    for page in pdf:
        image_count += len(page.get_images())

    return {
        "signature_found": image_count > 0
    }
@router.get("/my-documents")
def my_documents():

    db = SessionLocal()

    docs = db.query(Document).all()

    return docs