from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import GPT4AllEmbeddings

from app.vectordb.loader import load_and_split_pdf


def build_vector_store(pdf_dir, model_path, db_path):

    chunks = load_and_split_pdf(pdf_dir)

    embedder = GPT4AllEmbeddings(
        model_path=model_path
    )

    db = FAISS.from_documents(
        chunks,
        embedder
    )

    db.save_local(db_path)

    print(
        f"Saved vector DB to: {db_path} | Tổng số đoạn: {len(chunks)}"
    )