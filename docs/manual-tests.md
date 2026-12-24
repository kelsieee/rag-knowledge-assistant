| # | Query | Expected page | Level | Retrieved pages (top 5) | Hit? |
|---|---|---|---|---|---|
| 1 | Why do people put $$ around a function body, and can I avoid escaping every single quote? | 4.1. Lexical Structure | H | | |
| 2 | I want a column that is always the height in inches, calculated from the height in cm. How? | 5.4. Generated Columns | M | | |
| 3 | How do I make sure each user can only see their own rows in the same table? | 5.10. Row Security Policies | H | | |
| 4 | How can I split a huge table by date so old data is easy to drop? | 5.13. Table Partitioning | M | | |
| 5 | How do I get the new row's ID back right after an INSERT? | 6.4. Returning Data from Modified Rows | E | | |
| 6 | What's the difference between UNION and UNION ALL? | 7.4. Combining Queries ( UNION , INTERSECT , EXCEPT ) | E | | |
| 7 | Can one column hold several values, like a list of tags? | 8.15. Arrays | M | | |
| 8 | What is an index-only scan and when can Postgres use one? | 11.9. Index-Only Scans and Covering Indexes | E | | |
| 9 | How can I index only the rows where status is 'active'? | 11.8. Partial Indexes | M | | |
| 10 | How do I speed up searches on lower(email)? | 11.7. Indexes on Expressions | M | | |
| 11 | How can I lock rows when I read them so nobody else updates them? | 13.3. Explicit Locking | M | | |
| 12 | My transaction fails with "could not serialize access". What should my app do? | 13.5. Serialization Failure Handling | H | | |
| 13 | How do I see how Postgres plans to run my query? | 14.1. Using EXPLAIN | E | | |
| 14 | What's the fastest way to load millions of rows into a table? | 14.4. Populating a Database | M | | |
| 15 | How can I influence the order in which Postgres joins my tables? | 14.3. Controlling the Planner with Explicit JOIN Clauses | H | | |
| 16 | Why isn't my query using multiple CPU workers? | 15.2. When Can Parallel Query Be Used? | M | | |
| 17 | Why is my table still taking up disk space after I deleted half the rows? | 24.1. Routine Vacuuming | M | | |
| 18 | How do I dump one database to a plain SQL file? | 25.1. SQL Dump | E | | |
| 19 | How do I restore my database to exactly how it was at 3pm yesterday? | 25.3. Continuous Archiving and Point-in-Time Recovery (PITR) | M | | |
| 20 | what's the Postgres version of Oracle's ROWNUM? | 7.6. LIMIT and OFFSET | M | | |