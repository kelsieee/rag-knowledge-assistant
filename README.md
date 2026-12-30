# rag-knowledge-assistant
 
Ask a question about PostgreSQL and get an answer with numbered citations, drawn only from the official documentation. If the documentation doesn't cover the question, it says "I don't know" instead of guessing.
 
https://github.com/user-attachments/assets/46a434a4-1fd5-4786-a8b9-7f65e305d4fa

Stack: Python 3.11, PostgreSQL + pgvector, sentence-transformers (all-MiniLM-L6-v2), Claude Haiku 5.5, FastAPI, Streamlit, Docker Compose, Langfuse (optional tracing).
 
## How it works
 
```mermaid
flowchart LR
    U[User] --> UI[Streamlit UI :8501]
    UI -->|POST /ask| API[FastAPI :8000]
    API -->|embed question| E[all-MiniLM-L6-v2]
    E -->|query vector| DB[(Postgres + pgvector)]
    DB -->|top 5 chunks| API
    API -->|question + numbered passages| C[Claude Haiku 5.5]
    C -->|answer with citations| API
    API -->|answer + sources| UI
    API -.->|traces| L[Langfuse]
    subgraph setup["Setup, run once"]
        D[download_docs] --> I[ingest: chunk + embed]
    end
    I --> DB
```
 
More detail: [docs/architecture.md](docs/architecture.md).
 
## Run it
 
You need Docker Desktop and an Anthropic API key. Set a small monthly spend limit in the Anthropic Console first.
 
```
git clone https://github.com/kelsieee/rag-knowledge-assistant.git
cd rag-knowledge-assistant
cp .env.example .env
```
 
Open `.env` and replace the placeholders (at least your Anthropic API key and the database settings). Never commit `.env`.
 
```
docker compose up -d --build
docker compose run --rm setup
```
 
- The first build takes several minutes. The image is about 2.8 GB because of PyTorch.
- `setup` downloads 99 sections of the PostgreSQL 19 documentation and loads them (1,613 chunks).
- Open http://localhost:8501 for the app, or http://localhost:8000/docs for the API.
- Stop with `docker compose down`. `docker compose down -v` also deletes the database.
 
One question costs roughly $0.0001-0.0004 in Claude usage. Your question is sent to an external AI service, so don't enter confidential information.
 
### Tracing (optional)
 
Each question can be traced in [Langfuse](https://langfuse.com) (free cloud plan): add the three `LANGFUSE_` values from your project to `.env`. Without valid keys the app still works, but the logs show `Failed to export spans ... 401`.
 
## Results
 
All numbers are small-sample, hand-scored, and reported with their failures. Details: [docs/experiments.md](docs/experiments.md).
 
**Retrieval** (20 hand-written queries; a hit means the expected page is among the pages of the top 5 chunks. Expected pages were fixed before testing):
 
| Run | Chunks | Hit@5 | MRR |
|---|---|---|---|
| Character chunks 800/100 | 1,383 | 17/20 | 0.70 |
| **Paragraph-aware 800/100 (default)** | 1,613 | 17/20 | 0.67 |
| Paragraph-aware 400/50 | 3,400 | 16/20 | 0.66 |
| Paragraph-aware 1600/200 | 745 | 17/20 | 0.68 |
| Keyword only | - | 11/20 | 0.35 |
| Hybrid (keyword + vector, RRF) | - | 17/20 | 0.64 |
 
Paragraph-aware chunks are the default because the old character-chunk data can't be rebuilt from a fresh clone, not because they score better.
 
**Answers** (8 questions: 5 answerable, 3 out of scope; each answer checked claim by claim against the cited passages):
 
| Chunker | Correct | Partial | Wrong |
|---|---|---|---|
| Character 800/100 | 6 | 2 | 0 |
| Paragraph-aware 800/100 (default) | 5 | 2 | 1 |
 
With 8 questions, one question is 12.5 points, so the difference is within noise.
 
## Known limitations
 
- **English only.** A Korean question retrieved irrelevant passages and was refused (found by reading traces: [docs/trace-notes.md](docs/trace-notes.md)).
- **Page-level metric.** A hit means the right page was retrieved, not the right chunk. One test question got the right page but only chunks about the wrong isolation level, so the model correctly refused.
- **Out-of-scope questions still call Claude** with irrelevant passages. It refuses, but it is a wasted call.
- **Citations sometimes land inside code blocks.**
- Only 99 sections of the PostgreSQL docs are indexed, and the test sets were written by me (5 of the 8 answer questions with an AI assistant), so they are small and can't prove general quality.
 
## Ingestion behaviour
 
`python -m scripts.ingest` rebuilds the `chunks` table from scratch: it empties the table and re-inserts every chunk in one transaction. Running it twice gives the same row count (checked: 1,383 rows with the old chunker, 1,613 with the default), and a failed run rolls back, leaving the old data in place.
 
I chose a full rebuild over upserts on purpose. The corpus is small (99 sections, about 30 seconds to re-embed), and chunk boundaries change whenever the chunking settings change, so chunks have no stable identity to match on. For a much larger corpus that is edited often, upserts keyed on (url, chunk_index), plus deleting stale chunks, would be the better design.
 
Options: `--data`, `--chunker chars|blocks`, `--size`, `--overlap`.
 
## Tests
 
```
python -m pytest -q
```
 
17 pass and 1 is an expected failure (known mid-word chunk starts in the character chunker). The Claude call is faked, so tests need no API key.
 
## Data
 
The documentation text belongs to the PostgreSQL Global Development Group. This repo does not store it; `setup` downloads it from postgresql.org.
