from fastapi import APIRouter
from pydantic import BaseModel

from app.rag.query_rag import load_db
from app.rag.vinallm import build_prompt, ask_vina


router = APIRouter()

MODEL_PATH = "model/all-MiniLM-L6-v2-bf16-q4_k.gguf"
DB_PATH = "app/vectordb"


class Question(BaseModel):
    question: str


# @router.post("/ask")
# async def ask_question(q: Question):

#     db = load_db(MODEL_PATH, DB_PATH)

#     docs = db.similarity_search(q.question, k=3)

#     context = "\n\n".join(d.page_content for d in docs)

#     prompt = build_prompt(context, q.question)

#     answer = ask_vina(prompt)

#     return {
#         "question": q.question,
#         "answer": answer
#     }



#debug
@router.post("/ask")
async def ask_question(q: Question):

    db = load_db(MODEL_PATH, DB_PATH)

    docs = db.similarity_search(q.question, k=3)

    # DEBUG: in context
    for i, d in enumerate(docs):
        print(f"\n===== CONTEXT {i+1} =====")
        print(d.page_content)

    context = "\n\n".join(d.page_content for d in docs)

    prompt = build_prompt(context, q.question)

    answer = ask_vina(prompt)

    return {
        "question": q.question,
        "answer": answer
    }