# Architecture
 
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
 
## How a question flows
 
1. The Streamlit page sends the question to `POST /ask` (3-500 characters).
2. The API embeds the question with the same model used for the documents.
3. pgvector returns the 5 closest chunks by cosine distance.
4. The chunks are numbered and sent to Claude with a prompt that says: answer only from these passages, cite `[n]`, otherwise reply "I don't know based on the provided documentation."
5. The API returns the answer plus the 5 passages, so the UI can show each cited source.
6. Each call is traced in Langfuse (optional).
 
## Design choices
 
- **Full-rebuild ingestion** instead of upserts: the corpus is small, and chunk boundaries change with the chunking settings, so chunks have no stable identity. See the README.
- **Paragraph-aware chunks (800/100)** are the default so a fresh clone reproduces the published numbers. See `docs/experiments.md`.
- **Passage numbers = position in the search results**, so every citation can be checked against the exact passages the model saw.
 