import sys

from src.search import search

question = " ".join(sys.argv[1:])
for i, (title, idx, content, _) in enumerate(search(question, 5), 1):
    print(f"[{i}] {title} (chunk {idx})\n{content}\n")
