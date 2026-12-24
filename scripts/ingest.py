import json
from pathlib import Path

from sentence_transformers import SentenceTransformer

from src.chunking import chunk_text
from src.db import get_connection

DATA = Path("data/sections.jsonl")
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def load_chunks():
    rows = []
    with DATA.open(encoding="utf-8") as f:
        for line in f:
            section = json.loads(line)
            for i, content in enumerate(chunk_text(section["text"])):
                rows.append(
                    (section["chapter"], section["title"], section["url"], i, content)
                )
    return rows


def main():
    rows = load_chunks()
    print(f"{len(rows)} chunks to embed")
    model = SentenceTransformer(MODEL_NAME)
    embeddings = model.encode([r[4] for r in rows], batch_size=64, show_progress_bar=True)

    with get_connection() as conn:
        conn.execute("TRUNCATE chunks RESTART IDENTITY")
        with conn.cursor() as cur:
            cur.executemany(
                "INSERT INTO chunks "
                "(chapter, section_title, url, chunk_index, content, embedding) "
                "VALUES (%s, %s, %s, %s, %s, %s)",
                [(*row, emb) for row, emb in zip(rows, embeddings)],
            )
    print("Done")


if __name__ == "__main__":
    main()
