from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse
import shutil
from pathlib import Path
import re

from app.vectordb.loader import load_and_split_pdf
from app.vectordb.preprocess import clean_text
from app.rag.query_rag import load_db

router = APIRouter()

MODEL_PATH = "model/all-MiniLM-L6-v2-bf16-q4_k.gguf"
DB_PATH = "app/vectordb"


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        return JSONResponse(
            {"error": "File không phải PDF"},
            status_code=400
        )

    upload_dir = Path("uploaded_files")
    upload_dir.mkdir(exist_ok=True)

    filename = re.sub(r"[^\w\-.]", "_", file.filename)
    save_path = upload_dir / filename

    with open(save_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    docs = load_and_split_pdf(save_path)

    for doc in docs:
        doc.metadata["source"] = filename

    clean_docs = clean_text(docs)

    db = load_db(MODEL_PATH, DB_PATH)

    db.add_documents(clean_docs)

    db.save_local(DB_PATH)

    return {
        "message": "Upload thành công",
        "filename": filename,
        "chunks_added": len(clean_docs)
    }