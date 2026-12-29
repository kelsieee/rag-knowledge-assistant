# Chunking experiments (Week 9)

Same 20 queries and expected pages as the baseline, written and committed before any search ran.
Scoring rule fixed in advance: a hit means the expected page is among the pages of the top 5 chunks.
Model: all-MiniLM-L6-v2. Search: exact cosine distance.

| Run | Chunks | Hit@5 | Ranked first | In top 3 | MRR |
|---|---|---|---|---|---|
| Baseline: character chunker, 800/100 | 1,383 | 17/20 | 13 | 15 | about 0.70 |
| Block-aware chunker, 800/100 | 1,613 | 17/20 | 11 | 16 | 0.67 |
| Block-aware chunker, 400/50 | 3,400 | 16/20 | 12 | 13 | 0.66 |
| Block-aware chunker, 1600/200 | 745 | 17/20 | 11 | 16 | 0.68 |

## What I found

- Keeping paragraphs and code blocks together, and trying three chunk sizes, did not change
  the hit rate in a meaningful way. Differences of one or two queries are within noise on 20 queries.
- Queries #7 (arrays), #10 (`lower(email)` index) and #20 (Oracle ROWNUM) missed in every run,
  so the limit is probably not chunking. Hypotheses, not tested: the small embedding model
  matches on general wording more than on the exact feature; Oracle vocabulary is not bridged
  by the PostgreSQL docs.
- On #20, all top 5 chunks came from one page in some runs, which crowds out other pages.
- 19 of the 20 queries were written by someone other than me, so real-world queries may behave differently.

## Next

Test hybrid search (keyword plus vectors) and reranking against these same 20 queries.

## Known limitation of the character chunker

Chunks produced by the overlap can start in the middle of a word (for example "heck whether rows
were returned"). Found by inspecting random rows. It does not obviously hurt retrieval, but it looks
bad if chunk text is shown in a cited answer. The block-aware chunker starts chunks at paragraph
boundaries and does not have this problem. The baseline was left unchanged so its numbers stay comparable.
