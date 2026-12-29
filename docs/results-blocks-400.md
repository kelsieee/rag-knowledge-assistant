# Results: blocks chunker, 400 chars, 50 overlap

Model: all-MiniLM-L6-v2. Search: top 5 chunks by cosine distance.

Hit rate (expected page in top 5 chunks): 16/20  
Ranked first: 12/20  
In top 3: 13/20  
MRR: 0.66

| # | Expected page | Rank of first correct chunk | Pages retrieved (top 5 chunks) | Hit? |
|---|---|---|---|---|
| 1 | 4.1. Lexical Structure | 4 | 41.5. Basic Statements; 41.12. Tips for Developing in PL/pgSQL; 4.1. Lexical Structure | yes |
| 2 | 5.4. Generated Columns | 1 | 5.4. Generated Columns; 8.1. Numeric Types; 8.5. Date/Time Types | yes |
| 3 | 5.10. Row Security Policies | 1 | 5.10. Row Security Policies | yes |
| 4 | 5.13. Table Partitioning | 1 | 5.13. Table Partitioning | yes |
| 5 | 6.4. Returning Data from Modified Rows | 1 | 6.4. Returning Data from Modified Rows; 5.3. Identity Columns; 5.13. Table Partitioning | yes |
| 6 | 7.4. Combining Queries ( UNION , INTERSECT , EXCEPT ) | 1 | 7.4. Combining Queries ( UNION , INTERSECT , EXCEPT ) | yes |
| 7 | 8.15. Arrays | - | 8.14. JSON Types; 7.8. WITH Queries (Common Table Expressions); 7.7. VALUES Lists; 14.2. Statistics Used by the Planner; 5.5. Constraints | no |
| 8 | 11.9. Index-Only Scans and Covering Indexes | 2 | 24.1. Routine Vacuuming; 11.9. Index-Only Scans and Covering Indexes | yes |
| 9 | 11.8. Partial Indexes | - | 11.5. Combining Multiple Indexes; 11.9. Index-Only Scans and Covering Indexes; 41.5. Basic Statements; 8.14. JSON Types | no |
| 10 | 11.7. Indexes on Expressions | - | 8.13. XML Type; 11.9. Index-Only Scans and Covering Indexes; 8.14. JSON Types | no |
| 11 | 13.3. Explicit Locking | 1 | 13.3. Explicit Locking; 5.10. Row Security Policies; 13.4. Data Consistency Checks at the Application Level | yes |
| 12 | 13.5. Serialization Failure Handling | 5 | 13.2. Transaction Isolation; 13.4. Data Consistency Checks at the Application Level; 13.5. Serialization Failure Handling | yes |
| 13 | 14.1. Using EXPLAIN | 1 | 14.1. Using EXPLAIN; 24.1. Routine Vacuuming; 14.2. Statistics Used by the Planner; 15.2. When Can Parallel Query Be Used?; 11.12. Examining Index Usage | yes |
| 14 | 14.4. Populating a Database | 1 | 14.4. Populating a Database; 6.1. Inserting Data; 24.1. Routine Vacuuming; 11.12. Examining Index Usage | yes |
| 15 | 14.3. Controlling the Planner with Explicit JOIN Clauses | 1 | 14.3. Controlling the Planner with Explicit JOIN Clauses; 11.10. Operator Classes and Operator Families; 24.1. Routine Vacuuming; 11.4. Indexes and ORDER BY | yes |
| 16 | 15.2. When Can Parallel Query Be Used? | 4 | 15.3. Parallel Plans; 15.4. Parallel Safety; 15.1. How Parallel Query Works; 15.2. When Can Parallel Query Be Used? | yes |
| 17 | 24.1. Routine Vacuuming | 1 | 24.1. Routine Vacuuming; 5.13. Table Partitioning | yes |
| 18 | 25.1. SQL Dump | 1 | 25.1. SQL Dump | yes |
| 19 | 25.3. Continuous Archiving and Point-in-Time Recovery (PITR) | 1 | 25.3. Continuous Archiving and Point-in-Time Recovery (PITR); 25.1. SQL Dump | yes |
| 20 | 7.6. LIMIT and OFFSET | - | 41.13. Porting from Oracle PL/SQL; 8.1. Numeric Types; 41.5. Basic Statements | no |
