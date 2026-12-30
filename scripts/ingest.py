import argparse
import json
from pathlib import Path

from sentence_transformers import SentenceTransformer

from src.chunking import chunk_blocks, chunk_text
from src.db import get_connection

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
CHUNKERS = {"chars": chunk_text, "blocks": chunk_blocks}


def load_chunks(data: Path, chunker, size: int, overlap: int):
    rows = []
    with data.open(encoding="utf-8") as f:
        for line in f:
            section = json.loads(line)
            for i, content in enumerate(chunker(section["text"], size, overlap)):
                rows.append(
                    (section["chapter"], section["title"], section["url"], i, content)
                )
    return rows


def main():
    parser = argparse.ArgumentParser(description="Chunk, embed and store the docs.")
    parser.add_argument("--data", default="data/sections_blocks.jsonl")
    parser.add_argument("--chunker", choices=CHUNKERS, default="blocks")
    parser.add_argument("--size", type=int, default=800)
    parser.add_argument("--overlap", type=int, default=100)
    args = parser.parse_args()

    rows = load_chunks(Path(args.data), CHUNKERS[args.chunker], args.size, args.overlap)
    print(
        f"{len(rows)} chunks to embed "
        f"(data={args.data}, chunker={args.chunker}, size={args.size}, overlap={args.overlap})"
    )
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
