# Results: keyword only: Postgres full-text search, any word may match

Method: keyword. Embedding model: all-MiniLM-L6-v2. Top 5 chunks.

Hit rate (expected page in top 5 chunks): 11/20  
Ranked first: 4/20  
In top 3: 10/20  
MRR: 0.35

| # | Expected page | Rank of first correct chunk | Pages retrieved (top 5 chunks) | Hit? |
|---|---|---|---|---|
| 1 | 4.1. Lexical Structure | - | 41.2. Structure of PL/pgSQL; 41.5. Basic Statements; 41.12. Tips for Developing in PL/pgSQL; 8.17. Range Types | no |
| 2 | 5.4. Generated Columns | 1 | 5.4. Generated Columns; 11.9. Index-Only Scans and Covering Indexes; 5.1. Table Basics | yes |
| 3 | 5.10. Row Security Policies | 1 | 5.10. Row Security Policies; 7.2. Table Expressions; 4.2. Value Expressions | yes |
| 4 | 5.13. Table Partitioning | 2 | 5.1. Table Basics; 5.13. Table Partitioning; 5.9. Privileges | yes |
| 5 | 6.4. Returning Data from Modified Rows | - | 4.2. Value Expressions; 7.2. Table Expressions; 5.6. System Columns; 6.1. Inserting Data; 13.2. Transaction Isolation | no |
| 6 | 7.4. Combining Queries ( UNION , INTERSECT , EXCEPT ) | 2 | 7.8. WITH Queries (Common Table Expressions); 7.4. Combining Queries ( UNION , INTERSECT , EXCEPT ); 7.7. VALUES Lists | yes |
| 7 | 8.15. Arrays | - | 5.2. Default Values; 7.2. Table Expressions; 6.1. Inserting Data; 5.3. Identity Columns; 7.3. Select Lists | no |
| 8 | 11.9. Index-Only Scans and Covering Indexes | - | 11.5. Combining Multiple Indexes; 14.1. Using EXPLAIN; 11.3. Multicolumn Indexes; 11.8. Partial Indexes; 15.3. Parallel Plans | no |
| 9 | 11.8. Partial Indexes | 2 | 4.2. Value Expressions; 11.8. Partial Indexes; 7.2. Table Expressions; 14.1. Using EXPLAIN; 11.9. Index-Only Scans and Covering Indexes | yes |
| 10 | 11.7. Indexes on Expressions | - | 8.17. Range Types; 7.8. WITH Queries (Common Table Expressions); 5.11. Schemas; 4.3. Calling Functions | no |
| 11 | 13.3. Explicit Locking | 1 | 13.3. Explicit Locking; 13.2. Transaction Isolation | yes |
| 12 | 13.5. Serialization Failure Handling | - | 41.8. Transaction Management; 13.2. Transaction Isolation | no |
| 13 | 14.1. Using EXPLAIN | 3 | 15.2. When Can Parallel Query Be Used?; 15.3. Parallel Plans; 14.1. Using EXPLAIN; 15.1. How Parallel Query Works; 7.8. WITH Queries (Common Table Expressions) | yes |
| 14 | 14.4. Populating a Database | - | 7.2. Table Expressions; 5.10. Row Security Policies; 4.2. Value Expressions; 5.12. Inheritance | no |
| 15 | 14.3. Controlling the Planner with Explicit JOIN Clauses | 2 | 7.2. Table Expressions; 14.3. Controlling the Planner with Explicit JOIN Clauses | yes |
| 16 | 15.2. When Can Parallel Query Be Used? | 2 | 15.1. How Parallel Query Works; 15.2. When Can Parallel Query Be Used?; 7.8. WITH Queries (Common Table Expressions); 11.5. Combining Multiple Indexes; 41.5. Basic Statements | yes |
| 17 | 24.1. Routine Vacuuming | 4 | 5.10. Row Security Policies; 7.2. Table Expressions; 4.2. Value Expressions; 24.1. Routine Vacuuming; 6.3. Deleting Data | yes |
| 18 | 25.1. SQL Dump | 1 | 25.1. SQL Dump | yes |
| 19 | 25.3. Continuous Archiving and Point-in-Time Recovery (PITR) | - | 25.1. SQL Dump; 5.11. Schemas; 14.4. Populating a Database | no |
| 20 | 7.6. LIMIT and OFFSET | - | 5.10. Row Security Policies; 8.11. Text Search Types; 5.6. System Columns; 41.13. Porting from Oracle PL/SQL | no |
