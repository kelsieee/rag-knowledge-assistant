from src.keyword import keyword_search
from src.search import search


def hybrid_search(query: str, k: int = 5, pool: int = 20, c: int = 60):
    """Reciprocal Rank Fusion of vector search and keyword search."""
    scores: dict[tuple[str, int], float] = {}
    content: dict[tuple[str, int], str] = {}
    for results in (search(query, pool), keyword_search(query, pool)):
        for rank, (title, idx, text, _) in enumerate(results, 1):
            key = (title, idx)
            scores[key] = scores.get(key, 0.0) + 1 / (c + rank)
            content[key] = text
    best = sorted(scores, key=scores.get, reverse=True)[:k]
    return [(title, idx, content[(title, idx)], scores[(title, idx)]) for title, idx in best]
