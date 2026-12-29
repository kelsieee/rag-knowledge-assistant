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

## Week 10: retrieval methods

Same 800/100 character chunks, same 20 queries, same scoring rule. Keyword search uses Postgres
full-text search (any query word may match). Hybrid uses Reciprocal Rank Fusion over the top 20
of each method (c = 60). To set up keyword search, apply `scripts/schema_fts.sql` after `schema.sql`.

| Method | Hit@5 | Ranked first | In top 3 | MRR | Misses |
|---|---|---|---|---|---|
| Vector | 17/20 | 13 | 15 | 0.70 | #7, #10, #20 |
| Keyword only | 11/20 | 4 | 10 | 0.35 | #1, 5, 7, 8, 10, 12, 14, 19, 20 |
| Hybrid (RRF) | 17/20 | 10 | 15 | 0.64 | #7, #12, #20 |

- Keyword-only found nothing that vector search had missed. It is much weaker on natural-language questions.
- Hybrid fixed #10 (an index on `lower(email)`, which contains code-like terms) but broke #12:
  all five top chunks came from one page (13.2), crowding out the expected page.
- #7 and #20 still miss in every method. For #20 the expected page never mentions Oracle or ROWNUM,
  so no method matching on the query's words can find it.
- Net: hybrid is not better than vector on this test set. A difference of one or two queries is
  within noise with only 20 queries. I did not tune the fusion settings to these queries.

## Week 10: answers with citations

Claude Haiku 5.5, top 5 vector chunks, prompt v1 (answer only from numbered passages, cite them,
say "I don't know" otherwise). 8 questions written and committed before running: 5 answerable, 3 out of scope.
I checked claims against the cited passages by hand. Result: 6 correct, 2 partial, 0 wrong.

What went wrong and what I changed:
- **Truncated answers.** The first run used a 500-token limit, which cut an answer off mid-word
  (the model's thinking appears to count toward it). I raised it to 2000 and added a visible warning when
  an answer hits the limit. The first run is kept in `docs/answer-results-run1.md`.
- **Retrieval crowding.** For "READ COMMITTED vs SERIALIZABLE", all 5 chunks came from one page and none
  covered Read Committed. The model said so honestly instead of guessing (partial). Same pattern as retrieval misses #12 and #20.
- **Uncited claim.** One answer added "link points to its parent", which is in no passage and affects which
  direction the query walks the tree. Citations only help if you check them.
- Smaller issues: a citation placed inside a code block; chunks starting mid-word in the character chunker.
- Out-of-scope questions were all refused, including topics the model knows from training.

Caveats: 8 questions, 5 written by someone other than me, scored by one person. This shows the prompt behaved
on these cases, not that the assistant is reliable. I did not change the prompt or retrieval after seeing failures.
