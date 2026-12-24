import sys

from src.search import search


def main():
    query = " ".join(sys.argv[1:])
    if not query:
        print('Usage: python -m scripts.search_cli "your question"')
        return
    for rank, (title, idx, content, dist) in enumerate(search(query), start=1):
        print(f"{rank}. {title}  (chunk {idx}, distance {dist:.3f})")
        print("   " + content[:150].replace("\n", " ") + "...")


if __name__ == "__main__":
    main()
