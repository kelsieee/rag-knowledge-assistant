# Results: blocks chunker, 1600 chars, 200 overlap

Model: all-MiniLM-L6-v2. Search: top 5 chunks by cosine distance.

Hit rate (expected page in top 5 chunks): 17/20  
Ranked first: 11/20  
In top 3: 16/20  
MRR: 0.68

| # | Expected page | Rank of first correct chunk | Pages retrieved (top 5 chunks) | Hit? |
|---|---|---|---|---|
| 1 | 4.1. Lexical Structure | 1 | 4.1. Lexical Structure; 41.2. Structure of PL/pgSQL; 41.12. Tips for Developing in PL/pgSQL | yes |
| 2 | 5.4. Generated Columns | 2 | 8.1. Numeric Types; 5.4. Generated Columns; 8.5. Date/Time Types; 8.2. Monetary Types | yes |
| 3 | 5.10. Row Security Policies | 1 | 5.10. Row Security Policies | yes |
| 4 | 5.13. Table Partitioning | 1 | 5.13. Table Partitioning; 24.1. Routine Vacuuming | yes |
| 5 | 6.4. Returning Data from Modified Rows | 3 | 5.3. Identity Columns; 8.1. Numeric Types; 6.4. Returning Data from Modified Rows; 5.6. System Columns | yes |
| 6 | 7.4. Combining Queries ( UNION , INTERSECT , EXCEPT ) | 1 | 7.4. Combining Queries ( UNION , INTERSECT , EXCEPT ); 15.3. Parallel Plans; 7.8. WITH Queries (Common Table Expressions); 7.2. Table Expressions | yes |
| 7 | 8.15. Arrays | - | 7.7. VALUES Lists; 8.14. JSON Types; 5.1. Table Basics | no |
| 8 | 11.9. Index-Only Scans and Covering Indexes | 1 | 11.9. Index-Only Scans and Covering Indexes; 11.5. Combining Multiple Indexes; 11.1. Introduction | yes |
| 9 | 11.8. Partial Indexes | 4 | 11.9. Index-Only Scans and Covering Indexes; 41.5. Basic Statements; 11.8. Partial Indexes; 24.1. Routine Vacuuming | yes |
| 10 | 11.7. Indexes on Expressions | - | 11.1. Introduction; 14.1. Using EXPLAIN; 11.3. Multicolumn Indexes; 11.8. Partial Indexes | no |
| 11 | 13.3. Explicit Locking | 2 | 13.4. Data Consistency Checks at the Application Level; 13.3. Explicit Locking; 5.10. Row Security Policies | yes |
| 12 | 13.5. Serialization Failure Handling | 1 | 13.5. Serialization Failure Handling; 13.2. Transaction Isolation; 13.4. Data Consistency Checks at the Application Level | yes |
| 13 | 14.1. Using EXPLAIN | 1 | 14.1. Using EXPLAIN; 14.2. Statistics Used by the Planner; 24.1. Routine Vacuuming; 15.1. How Parallel Query Works | yes |
| 14 | 14.4. Populating a Database | 2 | 11.1. Introduction; 14.4. Populating a Database; 11.8. Partial Indexes; 11.12. Examining Index Usage; 41.7. Cursors | yes |
| 15 | 14.3. Controlling the Planner with Explicit JOIN Clauses | 1 | 14.3. Controlling the Planner with Explicit JOIN Clauses; 11.4. Indexes and ORDER BY; 7.2. Table Expressions; 7.5. Sorting Rows ( ORDER BY ) | yes |
| 16 | 15.2. When Can Parallel Query Be Used? | 2 | 15.1. How Parallel Query Works; 15.2. When Can Parallel Query Be Used?; 15.3. Parallel Plans; 24.1. Routine Vacuuming | yes |
| 17 | 24.1. Routine Vacuuming | 1 | 24.1. Routine Vacuuming; 5.13. Table Partitioning; 6.3. Deleting Data | yes |
| 18 | 25.1. SQL Dump | 1 | 25.1. SQL Dump | yes |
| 19 | 25.3. Continuous Archiving and Point-in-Time Recovery (PITR) | 1 | 25.3. Continuous Archiving and Point-in-Time Recovery (PITR); 25.2. File System Level Backup | yes |
| 20 | 7.6. LIMIT and OFFSET | - | 41.13. Porting from Oracle PL/SQL; 5.1. Table Basics; 8.1. Numeric Types | no |
