from pathlib import Path
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import GPT4AllEmbeddings

BASE_DIR = Path(__file__).resolve().parent.parent
VECTOR_DB_PATH = BASE_DIR / "vectordb"

def load_db(model_path):
    embedder = GPT4AllEmbeddings(model_path=model_path)
    db = FAISS.load_local(
        str(VECTOR_DB_PATH),
        embedder,
        allow_dangerous_deserialization=True
    )
    return db

def query_rag(db, query, k=3):
    docs = db.similarity_search(query, k=k)
    context = "\n\n".join(doc.page_content for doc in docs)
    return context
