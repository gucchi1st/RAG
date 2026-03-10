from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from app.rag.query_rag import load_db, query_rag
from app.rag.vinallm import build_prompt, ask_vina

router = APIRouter()

db = load_db("model/all-MiniLM-L6-v2-bf16-q4_k.gguf")


@router.post("/ask")
async def ask_api(req: Request):

    body = await req.json()
    query = body.get("question", "")

    if not query:
        return JSONResponse({"error": "Thiếu câu hỏi"}, status_code=400)

    context = query_rag(db, query, k=3)

    prompt = build_prompt(context, query)

    answer = ask_vina(prompt)

    return {"answer": answer}