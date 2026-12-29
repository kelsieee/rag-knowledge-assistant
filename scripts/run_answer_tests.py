from pathlib import Path

from src.answer import answer

TESTS = Path("docs/answer-tests.md")
OUT = Path("docs/answer-results.md")


def parse_rows():
    rows = []
    for line in TESTS.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[0].isdigit():
            rows.append((int(cells[0]), cells[1], cells[2], cells[3]))
    return rows


def main():
    parts = ["# Answer test results\n", "Scores are filled in by hand after reading each answer and its sources.\n"]
    total_cost = 0.0
    for num, question, kind, expected in parse_rows():
        text, sources, usage = answer(question)
        cost = usage.input_tokens * 0.10 / 1e6 + usage.output_tokens * 0.50 / 1e6
        total_cost += cost
        pages = list(dict.fromkeys(title for _, title, _ in sources))
        refused = text.strip().startswith("I don't know")
        if kind == "answerable":
            retrieved = "yes" if expected in pages else "NO"
        else:
            retrieved = "n/a"
        print(f"#{num} {kind:12s} refused={'yes' if refused else 'no ':3s} expected page retrieved={retrieved}")
        parts.append(
            f"\n## {num}. {question}\n\n"
            f"Type: {kind}. Expected: {expected}.\n\n"
            f"Refused: {'yes' if refused else 'no'}. Expected page retrieved: {retrieved}.\n\n"
            f"Pages retrieved: {'; '.join(pages)}\n\n"
            f"Answer:\n\n{text}\n\n"
            f"Your score (correct / wrong / partial) and notes: \n"
        )
    parts.append(f"\nTotal cost of this run: about ${total_cost:.4f}\n")
    OUT.write_text("\n".join(parts), encoding="utf-8")
    print(f"Saved to {OUT}. Total cost about ${total_cost:.4f}")


if __name__ == "__main__":
    main()
