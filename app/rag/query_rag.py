from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import GPT4AllEmbeddings


def load_db(model_path, db_path):

    embedder = GPT4AllEmbeddings(
        model_path=model_path
    )

    db = FAISS.load_local(
        db_path,
        embedder,
        allow_dangerous_deserialization=True
    )

    return db


def query_rag(db, query, k=3):

    docs = db.similarity_search(query, k=k)

    context = []
    sources = []

    for doc in docs:

        context.append(doc.page_content)

        source = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page", "")

        sources.append(f"{source} - page {page}")

    context_text = "\n\n".join(context)

    return {
        "context": context_text,
        "sources": sources,
        "docs": docs
    }