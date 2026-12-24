import re
import requests
from bs4 import BeautifulSoup

BASE = "https://www.postgresql.org/docs/19/"
CHAPTERS = {
    4: "sql-syntax", 5: "ddl", 6: "dml", 7: "queries", 8: "datatype",
    11: "indexes", 13: "mvcc", 14: "performance-tips", 15: "parallel-query",
    24: "maintenance", 25: "backup", 41: "plpgsql",
}
grand_total = 0
for num, slug in CHAPTERS.items():
    html = requests.get(BASE + slug + ".html", timeout=30).text
    soup = BeautifulSoup(html, "html.parser")
    if num == 5:
        print("Version:", soup.title.get_text(strip=True))
    pattern = re.compile(rf"^{num}\.\d+\.\s")
    titles = [a.get_text(" ", strip=True) for a in soup.find_all("a")]
    sections = list(dict.fromkeys(t for t in titles if pattern.match(t)))
    grand_total += len(sections)
    print(f"Chapter {num} ({slug}): {len(sections)} sections")

print("Total:", grand_total)