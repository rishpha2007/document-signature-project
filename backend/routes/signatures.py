from fastapi.responses import FileResponse
from fastapi import APIRouter, UploadFile, File
import shutil
import fitz

router = APIRouter()

@router.post("/upload-signature")
async def upload_signature(file: UploadFile = File(...)):
    path = f"signatures/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"signature": file.filename}


@router.post("/sign-pdf")
def sign_pdf():

    pdf = fitz.open("uploads/Alwin_resume (5).pdf")

    page = pdf[0]

    rect = fitz.Rect(400, 700, 520, 760)

    page.insert_image(
        rect,
        filename="signatures/WhatsApp Image 2026-06-11 at 1.07.49 PM.jpg"
    )

    pdf.save("signed_docs/signed_resume.pdf")

    return {"message": "PDF Signed Successfully"}
@router.get("/download-signed-pdf")
def download_signed_pdf():

    return FileResponse(
        path="signed_docs/signed_resume.pdf",
        media_type="application/pdf",
        filename="signed_resume.pdf"
    )