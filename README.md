# rag-knowledge-assistant
## Ingestion behaviour

`python -m scripts.ingest` rebuilds the `chunks` table from scratch: it empties the table and
re-inserts every chunk in one transaction. Running it twice gives the same 1,383 rows (checked),
and a failed run rolls back, leaving the old data in place.

I chose a full rebuild over upserts on purpose. The corpus is small (99 sections, about 30 seconds
to re-embed), and chunk boundaries change whenever the chunking settings change, so chunks have no
stable identity to match on. For a much larger corpus that is edited often, upserts keyed on
(url, chunk_index), plus deleting stale chunks, would be the better design.

Options: `--data`, `--chunker chars|blocks`, `--size`, `--overlap`. Chunking experiments are in
`docs/experiments.md`.
