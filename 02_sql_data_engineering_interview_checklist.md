# SQL for Data Engineering – Complete Interview Preparation Checklist

**Purpose:** Prepare SQL concepts, query-writing skills, database fundamentals, and practical data-engineering SQL scenarios for technical interviews.

**How to use:** Type `DONE` in the checkpoint column only after you understand the topic, can write queries independently, and have practised relevant examples.

## Progress summary

| Phase | Topic area | Checkpoint |
|---|---|---|
| 1 | Database and SQL Fundamentals |  |
| 2 | SQL Data Types and Operators |  |
| 3 | Filtering, Sorting and Basic Queries |  |
| 4 | SQL Functions and Expressions |  |
| 5 | Aggregation and Grouping |  |
| 6 | Joins and Set Operations |  |
| 7 | Subqueries, CTEs and Query Logic |  |
| 8 | Window Functions |  |
| 9 | Data Definition and Data Manipulation |  |
| 10 | Transactions, Constraints and Database Design |  |
| 11 | Advanced SQL for Data Engineering |  |
| 12 | Query Performance and Optimization |  |
| 13 | SQL Interview Coding Practice |  |

---

## Phase 1 – Database and SQL Fundamentals

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 1.1 | What is a database and why databases are used |  |
| 1.2 | DBMS vs RDBMS |  |
| 1.3 | Relational database concepts: tables, rows and columns |  |
| 1.4 | What is SQL and what SQL is used for |  |
| 1.5 | SQL command categories: DDL, DML, DQL, DCL and TCL |  |
| 1.6 | Database, schema, table, view and index |  |
| 1.7 | Primary key and candidate key |  |
| 1.8 | Foreign key and referential integrity |  |
| 1.9 | Super key and alternate key |  |
| 1.10 | Composite and surrogate keys |  |
| 1.11 | Natural key vs surrogate key |  |
| 1.12 | Unique key vs primary key |  |
| 1.13 | NULL: meaning and behaviour in SQL |  |
| 1.14 | SQL logical query processing order |  |
| 1.15 | SQL dialects: PostgreSQL, MySQL, SQL Server and Oracle |  |

## Phase 2 – SQL Data Types and Operators

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 2.1 | Numeric data types: SMALLINT, INT, BIGINT |  |
| 2.2 | DECIMAL/NUMERIC vs FLOAT/REAL |  |
| 2.3 | Character types: CHAR, VARCHAR and TEXT |  |
| 2.4 | DATE, TIME, TIMESTAMP and INTERVAL |  |
| 2.5 | Boolean and binary data types |  |
| 2.6 | PostgreSQL-specific types: UUID, JSON and JSONB |  |
| 2.7 | Choosing appropriate data types |  |
| 2.8 | Arithmetic operators |  |
| 2.9 | Comparison operators |  |
| 2.10 | Logical operators: AND, OR and NOT |  |
| 2.11 | BETWEEN and NOT BETWEEN |  |
| 2.12 | IN and NOT IN |  |
| 2.13 | LIKE and ILIKE pattern matching |  |
| 2.14 | Wildcards: percent (%) and underscore (_) |  |
| 2.15 | IS NULL and IS NOT NULL |  |
| 2.16 | Operator precedence and parentheses |  |
| 2.17 | Type casting and conversion: CAST and :: in PostgreSQL |  |

## Phase 3 – Filtering, Sorting and Basic Queries

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 3.1 | SELECT statement and selecting specific columns |  |
| 3.2 | SELECT DISTINCT |  |
| 3.3 | Column aliases using AS |  |
| 3.4 | WHERE clause |  |
| 3.5 | Combining conditions with AND, OR and NOT |  |
| 3.6 | Filtering with IN, BETWEEN and LIKE |  |
| 3.7 | Handling NULL in filtering conditions |  |
| 3.8 | ORDER BY ascending and descending |  |
| 3.9 | Sorting by multiple columns |  |
| 3.10 | LIMIT and OFFSET |  |
| 3.11 | FETCH FIRST and SQL-standard pagination |  |
| 3.12 | Column expressions and calculated columns |  |
| 3.13 | CASE WHEN conditional expressions |  |
| 3.14 | COALESCE and NULLIF |  |
| 3.15 | SQL three-valued logic: TRUE, FALSE and UNKNOWN |  |

## Phase 4 – SQL Functions and Expressions

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 4.1 | Scalar functions vs aggregate functions |  |
| 4.2 | String functions: CONCAT and CONCAT_WS |  |
| 4.3 | UPPER, LOWER and INITCAP |  |
| 4.4 | TRIM, LTRIM and RTRIM |  |
| 4.5 | LENGTH and CHAR_LENGTH |  |
| 4.6 | SUBSTRING and LEFT/RIGHT |  |
| 4.7 | REPLACE and POSITION |  |
| 4.8 | SPLIT_PART and string aggregation |  |
| 4.9 | Numeric functions: ROUND, CEIL and FLOOR |  |
| 4.10 | ABS, MOD and POWER |  |
| 4.11 | Date functions: CURRENT_DATE and CURRENT_TIMESTAMP |  |
| 4.12 | EXTRACT and date-part operations |  |
| 4.13 | DATE_TRUNC and date arithmetic |  |
| 4.14 | Age and interval calculations |  |
| 4.15 | Converting strings to dates and timestamps |  |
| 4.16 | NULL handling with COALESCE and NULLIF in expressions |  |
| 4.17 | Conditional logic with CASE WHEN |  |
| 4.18 | Conditional aggregation using CASE |  |

## Phase 5 – Aggregation and Grouping

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 5.1 | Aggregate functions: COUNT, SUM, AVG, MIN and MAX |  |
| 5.2 | COUNT(*) vs COUNT(column) vs COUNT(DISTINCT column) |  |
| 5.3 | GROUP BY single column |  |
| 5.4 | GROUP BY multiple columns |  |
| 5.5 | HAVING clause |  |
| 5.6 | WHERE vs HAVING |  |
| 5.7 | GROUP BY with expressions |  |
| 5.8 | Conditional aggregation |  |
| 5.9 | DISTINCT inside aggregate functions |  |
| 5.10 | Handling NULL values in aggregates |  |
| 5.11 | Aggregation at different granularities |  |
| 5.12 | GROUPING SETS |  |
| 5.13 | ROLLUP |  |
| 5.14 | CUBE |  |
| 5.15 | String aggregation: STRING_AGG |  |

## Phase 6 – Joins and Set Operations

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 6.1 | Why joins are required |  |
| 6.2 | INNER JOIN |  |
| 6.3 | LEFT JOIN / LEFT OUTER JOIN |  |
| 6.4 | RIGHT JOIN / RIGHT OUTER JOIN |  |
| 6.5 | FULL OUTER JOIN |  |
| 6.6 | CROSS JOIN |  |
| 6.7 | SELF JOIN |  |
| 6.8 | Joining more than two tables |  |
| 6.9 | Joining on multiple conditions |  |
| 6.10 | ON vs WHERE in joins |  |
| 6.11 | Finding unmatched records with LEFT JOIN and IS NULL |  |
| 6.12 | Anti join and semi join patterns |  |
| 6.13 | Many-to-many joins and duplicate row multiplication |  |
| 6.14 | UNION vs UNION ALL |  |
| 6.15 | INTERSECT |  |
| 6.16 | EXCEPT (or MINUS in some databases) |  |
| 6.17 | Set-operation column compatibility and ordering |  |
| 6.18 | Join cardinality and choosing the correct join |  |

## Phase 7 – Subqueries, CTEs and Query Logic

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 7.1 | What is a subquery |  |
| 7.2 | Scalar subqueries |  |
| 7.3 | Single-row and multiple-row subqueries |  |
| 7.4 | Correlated vs non-correlated subqueries |  |
| 7.5 | EXISTS and NOT EXISTS |  |
| 7.6 | IN vs EXISTS |  |
| 7.7 | ANY and ALL operators |  |
| 7.8 | Subqueries in SELECT, FROM and WHERE |  |
| 7.9 | Common Table Expressions (CTEs) |  |
| 7.10 | Multiple CTEs in one query |  |
| 7.11 | CTE vs subquery |  |
| 7.12 | Recursive CTEs |  |
| 7.13 | Hierarchical data queries using recursive CTEs |  |
| 7.14 | Lateral joins / LATERAL subqueries in PostgreSQL |  |
| 7.15 | Query readability and breaking complex logic into stages |  |

## Phase 8 – Window Functions

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 8.1 | What are window functions and why they are used |  |
| 8.2 | Window function syntax: OVER() |  |
| 8.3 | PARTITION BY |  |
| 8.4 | ORDER BY inside OVER() |  |
| 8.5 | ROW_NUMBER() |  |
| 8.6 | RANK() |  |
| 8.7 | DENSE_RANK() |  |
| 8.8 | ROW_NUMBER vs RANK vs DENSE_RANK |  |
| 8.9 | NTILE() |  |
| 8.10 | LAG() and LEAD() |  |
| 8.11 | FIRST_VALUE() and LAST_VALUE() |  |
| 8.12 | Running total using SUM() OVER() |  |
| 8.13 | Moving average using window frames |  |
| 8.14 | Window frame: ROWS vs RANGE |  |
| 8.15 | Cumulative count and cumulative metrics |  |
| 8.16 | Finding top N records per group |  |
| 8.17 | Finding the latest record per customer/entity |  |
| 8.18 | Comparing current and previous row values |  |
| 8.19 | Removing duplicates using ROW_NUMBER() |  |
| 8.20 | Gaps and islands problems |  |
| 8.21 | Percentage of total using window functions |  |
| 8.22 | Window functions vs GROUP BY |  |

## Phase 9 – Data Definition and Data Manipulation

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 9.1 | CREATE DATABASE and CREATE SCHEMA |  |
| 9.2 | CREATE TABLE |  |
| 9.3 | ALTER TABLE: add, modify and drop columns |  |
| 9.4 | DROP TABLE and TRUNCATE TABLE |  |
| 9.5 | INSERT INTO |  |
| 9.6 | INSERT multiple rows |  |
| 9.7 | INSERT INTO ... SELECT |  |
| 9.8 | UPDATE with WHERE |  |
| 9.9 | DELETE with WHERE |  |
| 9.10 | DELETE vs TRUNCATE vs DROP |  |
| 9.11 | UPSERT: INSERT ... ON CONFLICT in PostgreSQL |  |
| 9.12 | MERGE statement and supported database differences |  |
| 9.13 | CREATE TABLE AS SELECT (CTAS) |  |
| 9.14 | Temporary tables |  |
| 9.15 | Views and CREATE VIEW |  |
| 9.16 | Materialized views and refreshing them |  |
| 9.17 | Sequences and identity columns |  |
| 9.18 | RETURNING clause in PostgreSQL |  |

## Phase 10 – Transactions, Constraints and Database Design

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 10.1 | What is a database transaction |  |
| 10.2 | ACID properties |  |
| 10.3 | COMMIT and ROLLBACK |  |
| 10.4 | SAVEPOINT |  |
| 10.5 | Transaction isolation levels |  |
| 10.6 | Dirty reads, non-repeatable reads and phantom reads |  |
| 10.7 | Locks and concurrent transactions |  |
| 10.8 | Deadlocks and basic prevention |  |
| 10.9 | NOT NULL constraint |  |
| 10.10 | UNIQUE constraint |  |
| 10.11 | PRIMARY KEY constraint |  |
| 10.12 | FOREIGN KEY constraint |  |
| 10.13 | CHECK constraint |  |
| 10.14 | DEFAULT constraint |  |
| 10.15 | ON DELETE and ON UPDATE actions |  |
| 10.16 | Database normalization: 1NF, 2NF and 3NF |  |
| 10.17 | BCNF fundamentals |  |
| 10.18 | Functional dependencies |  |
| 10.19 | Normalization vs denormalization |  |
| 10.20 | OLTP vs OLAP database workloads |  |

## Phase 11 – Advanced SQL for Data Engineering

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 11.1 | Fact tables and dimension tables |  |
| 11.2 | Star schema and snowflake schema |  |
| 11.3 | Grain of a fact table |  |
| 11.4 | Measures, dimensions and surrogate keys |  |
| 11.5 | Slowly Changing Dimensions (SCD) overview |  |
| 11.6 | SCD Type 0, Type 1 and Type 2 |  |
| 11.7 | Implementing SCD Type 1 using SQL |  |
| 11.8 | Implementing SCD Type 2 using SQL |  |
| 11.9 | Deduplication using window functions |  |
| 11.10 | Incremental loading using timestamps or watermarks |  |
| 11.11 | Insert-only vs update-and-insert loading |  |
| 11.12 | Upsert patterns and idempotent SQL operations |  |
| 11.13 | Change Data Capture (CDC) concepts in database pipelines |  |
| 11.14 | Handling late-arriving facts and dimensions |  |
| 11.15 | Data quality checks using SQL |  |
| 11.16 | Reconciliation: source vs target counts and totals |  |
| 11.17 | Finding missing, extra and changed records |  |
| 11.18 | NULL, duplicate and referential-integrity checks |  |
| 11.19 | Working with JSON and JSONB in PostgreSQL |  |
| 11.20 | Extracting fields and querying nested JSON |  |
| 11.21 | Arrays and array functions in PostgreSQL |  |
| 11.22 | Date-based partitioning concepts |  |
| 11.23 | Table partitioning: range, list and hash |  |
| 11.24 | Bulk loading with PostgreSQL COPY |  |
| 11.25 | Staging tables and merge/load patterns |  |
| 11.26 | Generating date series and calendar tables |  |

## Phase 12 – Query Performance and Optimization

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 12.1 | What is query performance and why it matters |  |
| 12.2 | Index fundamentals |  |
| 12.3 | B-tree index basics |  |
| 12.4 | Single-column and composite indexes |  |
| 12.5 | Unique and partial indexes |  |
| 12.6 | When indexes help and when they do not |  |
| 12.7 | Index trade-offs: storage and write overhead |  |
| 12.8 | Clustered vs non-clustered index concepts (database dependent) |  |
| 12.9 | Reading query plans with EXPLAIN |  |
| 12.10 | EXPLAIN ANALYZE in PostgreSQL |  |
| 12.11 | Sequential scan vs index scan |  |
| 12.12 | Join algorithms: nested loop, hash join and merge join |  |
| 12.13 | Query cost and estimated vs actual rows |  |
| 12.14 | Avoiding SELECT * when unnecessary |  |
| 12.15 | Filtering early and reducing rows before joins |  |
| 12.16 | Sargable predicates and avoiding functions on indexed columns |  |
| 12.17 | Avoiding unnecessary DISTINCT and sorting |  |
| 12.18 | Optimizing joins and aggregation |  |
| 12.19 | Pagination: OFFSET vs keyset pagination |  |
| 12.20 | Database statistics and query planner basics |  |
| 12.21 | Partition pruning |  |
| 12.22 | Common causes of slow queries and how to investigate them |  |

## Phase 13 – SQL Interview Coding Practice

| No. | Problem | Checkpoint |
|---:|---|:---:|
| 13.1 | Find the second-highest salary |  |
| 13.2 | Find the Nth-highest salary |  |
| 13.3 | Find the highest salary in each department |  |
| 13.4 | Find the top 3 salaries in each department |  |
| 13.5 | Find employees earning more than their manager |  |
| 13.6 | Find duplicate records in a table |  |
| 13.7 | Delete duplicates while keeping one record |  |
| 13.8 | Find customers who never placed an order |  |
| 13.9 | Find departments with no employees |  |
| 13.10 | Calculate monthly revenue |  |
| 13.11 | Calculate running total of sales |  |
| 13.12 | Calculate month-over-month growth |  |
| 13.13 | Find the latest order for every customer |  |
| 13.14 | Find each customer's first and most recent transaction |  |
| 13.15 | Find consecutive login or activity days |  |
| 13.16 | Find gaps in dates or missing sequence numbers |  |
| 13.17 | Find customers who purchased in consecutive months |  |
| 13.18 | Calculate a moving average of daily sales |  |
| 13.19 | Calculate percentage contribution to total revenue |  |
| 13.20 | Pivot rows into columns using conditional aggregation |  |
| 13.21 | Unpivot columns into rows |  |
| 13.22 | Compare two tables and find missing records |  |
| 13.23 | Find records present in one table but not another |  |
| 13.24 | Identify overlapping date ranges |  |
| 13.25 | Build an SCD Type 2 update query |  |
| 13.26 | Write an incremental load query using a watermark |  |
| 13.27 | Upsert incoming records without creating duplicates |  |
| 13.28 | Validate source and target row counts and totals |  |
| 13.29 | Flatten or extract fields from JSON/JSONB data |  |
| 13.30 | Build an end-to-end SQL transformation using CTEs and window functions |  |
| 13.31 | Solve a business problem using joins, grouping and conditional aggregation |  |
| 13.32 | Explain and improve a slow SQL query |  |

---

## Recommended completion standard

Do not mark a topic complete just because you have read it. Use this standard for important topics:

| Requirement | Checkpoint |
|---|:---:|
| I understand the concept and can explain it clearly |  |
| I can write the SQL query without copying |  |
| I can solve at least 2–3 practice questions |  |
| I understand NULL behaviour and edge cases where relevant |  |
| I can explain the practical use in data engineering |  |
| I can explain performance implications where relevant |  |

## Recommended priority for Data Engineer interviews

1. SELECT, WHERE, ORDER BY, DISTINCT and CASE WHEN.
2. GROUP BY, HAVING and aggregate functions.
3. All major joins and join-related duplicate issues.
4. Subqueries, CTEs and EXISTS.
5. Window functions: ROW_NUMBER, RANK, DENSE_RANK, LAG and LEAD.
6. Date/time and string functions.
7. INSERT, UPDATE, DELETE, UPSERT and transactions.
8. Keys, constraints and normalization.
9. Deduplication, incremental loading and SCD Type 2.
10. Indexes, EXPLAIN and query optimization.
11. Practical SQL coding problems using realistic datasets.

## Database-specific note

This checklist uses broadly portable SQL concepts and includes PostgreSQL examples because PostgreSQL is a useful database to practise with. SQL syntax and feature availability vary across PostgreSQL, MySQL, SQL Server, Oracle, Snowflake and other platforms. Learn the concepts first, then practise the exact dialect named in a job description.

**Interview readiness rule:** Be able to write queries independently, explain why they work, handle NULLs and duplicate rows, reason about performance, and test the query against edge cases. Finishing the checklist alone does not guarantee interview success.
