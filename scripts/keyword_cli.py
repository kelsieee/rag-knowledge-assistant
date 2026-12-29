import sys

from src.keyword import keyword_search

for title, idx, content, score in keyword_search(" ".join(sys.argv[1:])):
    print(f"{score:.3f}  {title} (chunk {idx})")
