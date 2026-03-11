from app.vectordb.loader import load_and_split_pdf
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import GPT4AllEmbeddings
from pathlib import Path


PDF_FOLDER = "uploaded_files"
MODEL_PATH = "model/all-MiniLM-L6-v2-bf16-q4_k.gguf"
DB_PATH = "app/vectordb"


def build_db():

    print("Loading and splitting PDF...")

    chunks = load_and_split_pdf(PDF_FOLDER)

    print(f"Total chunks: {len(chunks)}")

    embedder = GPT4AllEmbeddings(model_path=MODEL_PATH)

    print("Creating FAISS index...")

    db = FAISS.from_documents(chunks, embedder)

    Path(DB_PATH).mkdir(exist_ok=True)

    db.save_local(DB_PATH)

    print("Vector database created successfully!")
    print("Location:", DB_PATH)


if __name__ == "__main__":
    build_db()