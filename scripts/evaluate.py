from pathlib import Path

from src.db import get_connection
from src.search import search

TESTS = Path("docs/manual-tests.md")
OUT = Path("docs/results-baseline.md")
K = 5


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
    titles = all_titles()
    tests = parse_rows()
    table = [
        "| # | Expected page | Rank of first correct chunk | Pages retrieved (top 5 chunks) | Hit? |",
        "|---|---|---|---|---|",
    ]
    hits = 0
    scored = 0
    for num, query, expected_cell in tests:
        accepted = [t for t in titles if t in expected_cell]
        if not accepted:
            print(f"#{num}: no valid page title found in: {expected_cell}")
            continue
        scored += 1
        retrieved = [row[0] for row in search(query, K)]
        rank = next((i for i, t in enumerate(retrieved, 1) if t in accepted), None)
        hit = rank is not None
        hits += hit
        unique = list(dict.fromkeys(retrieved))
        print(f"#{num:2d} {'HIT ' if hit else 'MISS'} rank={rank}  expected={accepted[0]}")
        if not hit:
            print("      got:", "; ".join(unique))
        table.append(
            f"| {num} | {accepted[0]} | {rank or '-'} | {'; '.join(unique)} | {'yes' if hit else 'no'} |"
        )

    summary = f"Hit rate (expected page in top {K} chunks): {hits}/{scored}"
    print(summary)
    header = (
        "# Baseline results\n\n"
        "Model: all-MiniLM-L6-v2. Chunks: 800 characters, 100 overlap. "
        f"Search: top {K} chunks by cosine distance.\n\n{summary}\n\n"
    )
    OUT.write_text(header + "\n".join(table) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
