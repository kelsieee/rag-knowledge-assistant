import re

from src.db import get_connection


def keyword_search(query: str, k: int = 5):
    """Full-text search. Any query word may match (OR), ranked by how well chunks match."""
    words = re.findall(r"\w+", query.lower())
    if not words:
        return []
    tsquery = " | ".join(words)
    with get_connection() as conn:
        return conn.execute(
            "SELECT section_title, chunk_index, content, ts_rank_cd(content_tsv, q) AS score "
            "FROM chunks, to_tsquery('english', %s) AS q "
            "WHERE content_tsv @@ q "
            "ORDER BY score DESC LIMIT %s",
            (tsquery, k),
        ).fetchall()
