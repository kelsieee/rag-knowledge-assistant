import json
import re
import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE = "https://www.postgresql.org/docs/19/"
CHAPTERS = {
    4: "sql-syntax", 5: "ddl", 6: "dml", 7: "queries", 8: "datatype",
    11: "indexes", 13: "mvcc", 14: "performance-tips", 15: "parallel-query",
    24: "maintenance", 25: "backup", 41: "plpgsql",
}
OUT = Path("data/sections_blocks.jsonl")
HEADERS = {"User-Agent": "rag-knowledge-assistant (learning project)"}
BLOCK_TAGS = ["h1", "h2", "h3", "h4", "p", "pre", "li", "tr", "dt", "dd"]


def get_soup(url):
    r = requests.get(url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return BeautifulSoup(r.text, "html.parser")


def section_links(num, slug):
    chapter_url = BASE + slug + ".html"
    soup = get_soup(chapter_url)
    pattern = re.compile(rf"^{num}\.\d+\.\s")
    found = {}
    for a in soup.find_all("a", href=True):
        title = a.get_text(" ", strip=True)
        if pattern.match(title):
            found.setdefault(title, urljoin(chapter_url, a["href"]))
    return found


def page_text(url):
    soup = get_soup(url)
    main = soup.find(id="docContent") or soup.body
    for tag in main.select(".navheader, .navfooter, .toc"):
        tag.decompose()
    for a in main.find_all("a"):
        if a.get_text(strip=True) == "#":
            a.decompose()
    blocks = []
    for el in main.find_all(BLOCK_TAGS):
        if el.find(BLOCK_TAGS):
            continue
        if el.name == "pre":
            text = el.get_text().strip("\n")
        elif el.name == "tr":
            text = el.get_text(" | ", strip=True)
        else:
            text = " ".join(el.get_text().split())
        if text:
            blocks.append(text)
    return "\n\n".join(blocks)


def main():
    OUT.parent.mkdir(exist_ok=True)
    count = 0
    with OUT.open("w", encoding="utf-8") as f:
        for num, slug in CHAPTERS.items():
            for title, url in section_links(num, slug).items():
                text = page_text(url)
                record = {"chapter": num, "title": title, "url": url, "text": text}
                f.write(json.dumps(record) + "\n")
                count += 1
                print(f"{count:3d}  {title}  ({len(text)} chars)")
                time.sleep(0.5)
    print("Saved", count, "sections to", OUT)


if __name__ == "__main__":
    main()
