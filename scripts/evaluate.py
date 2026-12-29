import argparse
from pathlib import Path

from src.db import get_connection
from src.hybrid import hybrid_search
from src.keyword import keyword_search
from src.search import search

TESTS = Path("docs/manual-tests.md")
K = 5
METHODS = {"vector": search, "keyword": keyword_search, "hybrid": hybrid_search}


def all_titles():
    with get_connection() as conn:
        rows = conn.execute("SELECT DISTINCT section_title FROM chunks").fetchall()
    return [r[0] for r in rows]


def parse_rows():
    rows = []
    for line in TESTS.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0].isdigit():
            rows.append((int(cells[0]), cells[1], cells[2]))
    return rows


def main():
    parser = argparse.ArgumentParser(description="Score retrieval on the 20 test queries.")
    parser.add_argument("--out", default="docs/results-latest.md")
    parser.add_argument("--label", default="unlabelled run")
    parser.add_argument("--method", choices=METHODS, default="vector")
    args = parser.parse_args()
    out = Path(args.out)

    titles = all_titles()
    tests = parse_rows()
    table = [
        "| # | Expected page | Rank of first correct chunk | Pages retrieved (top 5 chunks) | Hit? |",
        "|---|---|---|---|---|",
    ]
    hits = 0
    scored = 0
    first = 0
    top3 = 0
    rr_total = 0.0
    for num, query, expected_cell in tests:
        accepted = [t for t in titles if t in expected_cell]
        if not accepted:
            print(f"#{num}: no valid page title found in: {expected_cell}")
            continue
        scored += 1
        retrieved = [row[0] for row in METHODS[args.method](query, K)]
        rank = next((i for i, t in enumerate(retrieved, 1) if t in accepted), None)
        hit = rank is not None
        hits += hit
        first += rank == 1
        top3 += rank is not None and rank <= 3
        rr_total += 1 / rank if rank else 0
        unique = list(dict.fromkeys(retrieved))
        print(f"#{num:2d} {'HIT ' if hit else 'MISS'} rank={rank}  expected={accepted[0]}")
        if not hit:
            print("      got:", "; ".join(unique))
        table.append(
            f"| {num} | {accepted[0]} | {rank or '-'} | {'; '.join(unique)} | {'yes' if hit else 'no'} |"
        )

    summary = (
        f"Hit rate (expected page in top {K} chunks): {hits}/{scored}\n"
        f"Ranked first: {first}/{scored}\n"
        f"In top 3: {top3}/{scored}\n"
        f"MRR: {rr_total / scored:.2f}"
    )
    print(summary)
    header = (
        f"# Results: {args.label}\n\n"
        f"Method: {args.method}. Embedding model: all-MiniLM-L6-v2. Top {K} chunks.\n\n"
        f"{summary.replace(chr(10), '  ' + chr(10))}\n\n"
    )
    out.write_text(header + "\n".join(table) + "\n", encoding="utf-8")
    print(f"Saved to {out}")


if __name__ == "__main__":
    main()
