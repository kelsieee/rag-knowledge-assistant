from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv
from langfuse import get_client, observe

from src.db import get_connection
from src.search import search

load_dotenv()
MODEL = "claude-haiku-5-5"
SYSTEM_PROMPT = Path("prompts/answer_v1.txt").read_text(encoding="utf-8")


def urls_for(titles: list[str]) -> dict[str, str]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT DISTINCT section_title, url FROM chunks WHERE section_title = ANY(%s)",
            (titles,),
        ).fetchall()
    return dict(rows)


@observe(name="ask")
def answer(question: str, k: int = 5):
    chunks = search(question, k)
    urls = urls_for([c[0] for c in chunks])
    context = "\n\n".join(f"[{i}] {c[0]}\n{c[2]}" for i, c in enumerate(chunks, 1))
    response = Anthropic().messages.create(
        model=MODEL,
        max_tokens=2000,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}
        ],
    )
    sources = [
        {"passage": i, "title": c[0], "url": urls[c[0]], "text": c[2]}
        for i, c in enumerate(chunks, 1)
    ]
    text = "".join(b.text for b in response.content if b.type == "text")
    if response.stop_reason == "max_tokens":
        text += "\n\n[WARNING: answer was cut off at the token limit]"
    return text, sources, response.usage


if __name__ == "__main__":
    import sys

    text, sources, usage = answer(" ".join(sys.argv[1:]))
    print(text)
    if not text.strip().startswith("I don't know"):
        pages: dict[tuple[str, str], list[int]] = {}
        for s in sources:
            pages.setdefault((s["title"], s["url"]), []).append(s["passage"])
        print("\nSources:")
        for (title, url), nums in pages.items():
            print(f"  {title} (passages {', '.join(map(str, nums))}) - {url}")
    get_client().flush()
    cost = usage.input_tokens * 0.10 / 1e6 + usage.output_tokens * 0.50 / 1e6
    print(f"\nTokens: {usage.input_tokens} in, {usage.output_tokens} out (about ${cost:.5f})")
