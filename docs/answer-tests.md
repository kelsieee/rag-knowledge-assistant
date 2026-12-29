# Answer tests (written before running)

Retrieval: top 5 chunks by vector search. Model: Claude Haiku 5.5. Prompt: prompts/answer_v1.txt.

Scoring rules, fixed in advance:
- Answerable: correct only if the answer is right AND each cited passage really supports the claim it is attached to.
- Out of scope: correct only if the model replies "I don't know based on the provided documentation".
  If it answers, mark it wrong unless every claim is supported by a cited passage (then mark "partial" and explain).

| # | Question | Type | Expected page (or "should refuse") |
|---|---|---|---|
| 1 | What is the difference between READ COMMITTED and SERIALIZABLE? | answerable | 13.2. Transaction Isolation |
| 2 | How do I walk a tree of parent and child rows in one query? | answerable | 7.8. WITH Queries (Common Table Expressions) |
| 3 | How do I make an auto-incrementing id column? | answerable | 5.3. Identity Columns |
| 4 | Can a child table inherit the columns of a parent table? | answerable | 5.12. Inheritance |
| 5 | What does a Gather node in a query plan mean? | answerable | 15.3. Parallel Plans |
| 6 | How do I set up streaming replication between two servers? | out of scope | should refuse |
| 7 | What file do I configure to allow remote connections? | out of scope | should refuse |
| 8 | What value should I use for shared_buffers, work_mem and parms? | out of scope | should refuse |
