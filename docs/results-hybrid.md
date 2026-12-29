# Results: hybrid: vector + keyword, Reciprocal Rank Fusion (pool 20, c 60)

Method: hybrid. Embedding model: all-MiniLM-L6-v2. Top 5 chunks.

Hit rate (expected page in top 5 chunks): 17/20  
Ranked first: 10/20  
In top 3: 15/20  
MRR: 0.64

| # | Expected page | Rank of first correct chunk | Pages retrieved (top 5 chunks) | Hit? |
|---|---|---|---|---|
| 1 | 4.1. Lexical Structure | 5 | 41.2. Structure of PL/pgSQL; 41.12. Tips for Developing in PL/pgSQL; 4.1. Lexical Structure | yes |
| 2 | 5.4. Generated Columns | 1 | 5.4. Generated Columns; 8.1. Numeric Types; 11.9. Index-Only Scans and Covering Indexes | yes |
| 3 | 5.10. Row Security Policies | 1 | 5.10. Row Security Policies; 5.1. Table Basics | yes |
| 4 | 5.13. Table Partitioning | 1 | 5.13. Table Partitioning; 5.1. Table Basics | yes |
| 5 | 6.4. Returning Data from Modified Rows | 2 | 5.6. System Columns; 6.4. Returning Data from Modified Rows; 8.1. Numeric Types; 4.2. Value Expressions; 5.3. Identity Columns | yes |
| 6 | 7.4. Combining Queries ( UNION , INTERSECT , EXCEPT ) | 1 | 7.4. Combining Queries ( UNION , INTERSECT , EXCEPT ); 7.8. WITH Queries (Common Table Expressions); 7.7. VALUES Lists | yes |
| 7 | 8.15. Arrays | - | 6.1. Inserting Data; 7.7. VALUES Lists; 7.3. Select Lists; 5.1. Table Basics | no |
| 8 | 11.9. Index-Only Scans and Covering Indexes | 3 | 11.5. Combining Multiple Indexes; 11.1. Introduction; 11.9. Index-Only Scans and Covering Indexes; 11.2. Index Types | yes |
| 9 | 11.8. Partial Indexes | 4 | 41.5. Basic Statements; 4.2. Value Expressions; 14.1. Using EXPLAIN; 11.8. Partial Indexes; 13.2. Transaction Isolation | yes |
| 10 | 11.7. Indexes on Expressions | 2 | 8.13. XML Type; 11.7. Indexes on Expressions; 8.17. Range Types; 11.8. Partial Indexes | yes |
| 11 | 13.3. Explicit Locking | 1 | 13.3. Explicit Locking; 6.2. Updating Data | yes |
| 12 | 13.5. Serialization Failure Handling | - | 13.2. Transaction Isolation | no |
| 13 | 14.1. Using EXPLAIN | 2 | 15.2. When Can Parallel Query Be Used?; 14.1. Using EXPLAIN; 15.1. How Parallel Query Works; 41.5. Basic Statements | yes |
| 14 | 14.4. Populating a Database | 1 | 14.4. Populating a Database; 7.2. Table Expressions; 11.12. Examining Index Usage; 4.2. Value Expressions; 11.1. Introduction | yes |
| 15 | 14.3. Controlling the Planner with Explicit JOIN Clauses | 1 | 14.3. Controlling the Planner with Explicit JOIN Clauses; 7.2. Table Expressions | yes |
| 16 | 15.2. When Can Parallel Query Be Used? | 2 | 15.1. How Parallel Query Works; 15.2. When Can Parallel Query Be Used?; 7.8. WITH Queries (Common Table Expressions) | yes |
| 17 | 24.1. Routine Vacuuming | 1 | 24.1. Routine Vacuuming; 6.3. Deleting Data; 5.10. Row Security Policies; 5.13. Table Partitioning | yes |
| 18 | 25.1. SQL Dump | 1 | 25.1. SQL Dump; 25.2. File System Level Backup | yes |
| 19 | 25.3. Continuous Archiving and Point-in-Time Recovery (PITR) | 1 | 25.3. Continuous Archiving and Point-in-Time Recovery (PITR); 25.2. File System Level Backup; 25.1. SQL Dump | yes |
| 20 | 7.6. LIMIT and OFFSET | - | 41.13. Porting from Oracle PL/SQL | no |
