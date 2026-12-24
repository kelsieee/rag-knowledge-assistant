from sentence_transformers import SentenceTransformer

from src.db import get_connection

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
_model = None


def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model


def search(query: str, k: int = 5):
    embedding = get_model().encode(query)
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT section_title, chunk_index, content, embedding <=> %s AS distance "
            "FROM chunks ORDER BY embedding <=> %s LIMIT %s",
            (embedding, embedding, k),
        ).fetchall()
    return rows
