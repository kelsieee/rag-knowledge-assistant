# Results: v0.1.0 defaults: paragraph-aware chunks, 800 chars, 100 overlap

Method: vector. Embedding model: all-MiniLM-L6-v2. Top 5 chunks.

Hit rate (expected page in top 5 chunks): 17/20  
Ranked first: 11/20  
In top 3: 16/20  
MRR: 0.67

| # | Expected page | Rank of first correct chunk | Pages retrieved (top 5 chunks) | Hit? |
|---|---|---|---|---|
| 1 | 4.1. Lexical Structure | 1 | 4.1. Lexical Structure; 41.12. Tips for Developing in PL/pgSQL; 41.2. Structure of PL/pgSQL | yes |
| 2 | 5.4. Generated Columns | 1 | 5.4. Generated Columns; 8.1. Numeric Types; 8.5. Date/Time Types | yes |
| 3 | 5.10. Row Security Policies | 1 | 5.10. Row Security Policies | yes |
| 4 | 5.13. Table Partitioning | 1 | 5.13. Table Partitioning | yes |
| 5 | 6.4. Returning Data from Modified Rows | 1 | 6.4. Returning Data from Modified Rows; 8.1. Numeric Types; 5.3. Identity Columns; 5.6. System Columns | yes |
| 6 | 7.4. Combining Queries ( UNION , INTERSECT , EXCEPT ) | 1 | 7.4. Combining Queries ( UNION , INTERSECT , EXCEPT ); 7.2. Table Expressions | yes |
| 7 | 8.15. Arrays | - | 7.7. VALUES Lists; 5.1. Table Basics; 8.14. JSON Types | no |
| 8 | 11.9. Index-Only Scans and Covering Indexes | 2 | 24.1. Routine Vacuuming; 11.9. Index-Only Scans and Covering Indexes; 11.1. Introduction; 11.5. Combining Multiple Indexes | yes |
| 9 | 11.8. Partial Indexes | 3 | 41.5. Basic Statements; 11.9. Index-Only Scans and Covering Indexes; 11.8. Partial Indexes; 8.14. JSON Types | yes |
| 10 | 11.7. Indexes on Expressions | - | 11.9. Index-Only Scans and Covering Indexes; 11.1. Introduction; 11.8. Partial Indexes; 14.4. Populating a Database; 8.14. JSON Types | no |
| 11 | 13.3. Explicit Locking | 5 | 5.10. Row Security Policies; 13.4. Data Consistency Checks at the Application Level; 13.2. Transaction Isolation; 13.3. Explicit Locking | yes |
| 12 | 13.5. Serialization Failure Handling | 3 | 13.2. Transaction Isolation; 13.4. Data Consistency Checks at the Application Level; 13.5. Serialization Failure Handling | yes |
| 13 | 14.1. Using EXPLAIN | 1 | 14.1. Using EXPLAIN; 14.2. Statistics Used by the Planner | yes |
| 14 | 14.4. Populating a Database | 2 | 11.12. Examining Index Usage; 14.4. Populating a Database; 5.13. Table Partitioning; 24.1. Routine Vacuuming | yes |
| 15 | 14.3. Controlling the Planner with Explicit JOIN Clauses | 1 | 14.3. Controlling the Planner with Explicit JOIN Clauses; 11.4. Indexes and ORDER BY; 7.2. Table Expressions | yes |
| 16 | 15.2. When Can Parallel Query Be Used? | 2 | 15.3. Parallel Plans; 15.2. When Can Parallel Query Be Used?; 15.1. How Parallel Query Works | yes |
| 17 | 24.1. Routine Vacuuming | 1 | 24.1. Routine Vacuuming | yes |
| 18 | 25.1. SQL Dump | 1 | 25.1. SQL Dump | yes |
| 19 | 25.3. Continuous Archiving and Point-in-Time Recovery (PITR) | 1 | 25.3. Continuous Archiving and Point-in-Time Recovery (PITR); 25.1. SQL Dump | yes |
| 20 | 7.6. LIMIT and OFFSET | - | 41.13. Porting from Oracle PL/SQL | no |
