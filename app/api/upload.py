from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse
import shutil
from pathlib import Path
import re

from vectordb.build_vector_db import build_vector_store
from app.rag.query_rag import load_db

router = APIRouter()

db = load_db("model/all-MiniLM-L6-v2-bf16-q4_k.gguf")


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        return JSONResponse({"error": "File không phải PDF"}, status_code=400)

    UPLOAD_DIR = Path("uploaded_files")
    UPLOAD_DIR.mkdir(exist_ok=True)

    filename = re.sub(r"[^\w\-.]", "_", file.filename)
    save_path = UPLOAD_DIR / filename

    with open(save_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    build_vector_store(
        "uploaded_files",
        "model/all-MiniLM-L6-v2-bf16-q4_k.gguf",
        "vectordb"
    )

    global db
    db = load_db("model/all-MiniLM-L6-v2-bf16-q4_k.gguf")

    return {"filename": filename}