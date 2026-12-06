# First Contact — Uber (SQL)

## Problem

Given an `api_calls` table, report each normalized endpoint's average first-contact latency, ordered from slowest to fastest.

A first contact means the first API call made by a visitor to a particular endpoint. A visitor is identified by `user_id`; all calls where `user_id IS NULL` belong to the same anonymous visitor.

Endpoint spellings with surrounding spaces or trailing slashes must be treated as the same endpoint. Fractional digits in each selected latency are dropped before averaging.

## Table

`api_calls`

| Column | Type |
|---|---|
| call_id | INTEGER |
| endpoint | TEXT |
| method | TEXT |
| status | INTEGER |
| latency | REAL |
| user_id | INTEGER |
| call_time | TIMESTAMP |
| err_msg | TEXT |

## Accepted solution pattern

```sql
SELECT
    endpoint,
    CAST(AVG(FLOOR(latency)) AS INTEGER) AS avg_initial_call_latency
FROM (
    SELECT
        RTRIM(TRIM(endpoint), '/') AS endpoint,
        latency,
        ROW_NUMBER() OVER (
            PARTITION BY user_id, RTRIM(TRIM(endpoint), '/')
            ORDER BY call_time
        ) AS rn
    FROM api_calls
) AS first_calls
WHERE rn = 1
GROUP BY endpoint
ORDER BY avg_initial_call_latency DESC;
```

## How the query works

### 1. Normalize endpoint spellings

`TRIM(endpoint)` removes spaces from the beginning and end.

`RTRIM(..., '/')` removes trailing slash characters.

For example, `' /api/v1/search/ '` becomes `'/api/v1/search'`.

The expression is repeated in `SELECT` and `PARTITION BY` so equivalent endpoint spellings are ranked together.

### 2. Rank calls per visitor and endpoint

`ROW_NUMBER()` assigns 1, 2, 3, ... within each partition.

`PARTITION BY user_id, normalized endpoint expression` starts a separate sequence for each user-endpoint pair. NULL user IDs are grouped together in the same endpoint partition, so all anonymous calls to a given endpoint count as one visitor.

`ORDER BY call_time` puts the earliest call first.

### 3. Keep only first contacts

`WHERE rn = 1` retains the first call in each user-endpoint partition.

### 4. Drop fractional latency digits, then average

`FLOOR(latency)` rounds each non-negative latency down to its whole-millisecond value.

For example:
- `FLOOR(403.9)` = `403`
- `FLOOR(272.8)` = `272`

Then `AVG()` calculates the average of those whole-millisecond values for each endpoint.

Finally, `CAST(... AS INTEGER)` converts the average to the integer result expected by this challenge. Integer-cast behavior can differ by SQL dialect; the challenge's expected output is consistent with discarding the fractional part of the average at this final step. Do not replace this with `ROUND(AVG(...))`, which can produce a result one millisecond higher.

### 5. Group and sort

`GROUP BY endpoint` produces one row per normalized endpoint.

`ORDER BY avg_initial_call_latency DESC` puts the highest average latency first (the slowest endpoint).

## Dry run

Use this small example:

| call_id | user_id | endpoint | call_time | latency |
|---:|---:|---|---|---:|
| 1 | 10 | /search | 09:00 | 300.8 |
| 2 | 10 | /search/ | 09:05 | 500.4 |
| 3 | 10 | /login | 09:02 | 200.9 |
| 4 | 20 |  /search  | 09:03 | 400.7 |
| 5 | NULL | /search | 09:01 | 100.9 |
| 6 | NULL | /search/ | 09:06 | 900.2 |

### After endpoint normalization and row numbering

| call_id | user_id | normalized_endpoint | latency | rn |
|---:|---:|---|---:|---:|
| 1 | 10 | /search | 300.8 | 1 |
| 2 | 10 | /search | 500.4 | 2 |
| 3 | 10 | /login | 200.9 | 1 |
| 4 | 20 | /search | 400.7 | 1 |
| 5 | NULL | /search | 100.9 | 1 |
| 6 | NULL | /search | 900.2 | 2 |

Notice:
- Calls 1 and 2 are the same user and normalized endpoint; keep call 1.
- Calls 5 and 6 both have NULL user IDs and the same normalized endpoint; they form one anonymous visitor, so keep call 5.
- User 10's `/login` call is a separate endpoint partition, so keep call 3 too.

### After filtering to rn = 1 and applying FLOOR

| endpoint | first-contact latency values |
|---|---|
| /search | 300, 400, 100 |
| /login | 200 |

### Final averages and integer conversion

- `/search`: (300 + 400 + 100) / 3 = 266.67; integer result = **266**
- `/login`: 200 / 1 = **200**

| endpoint | avg_initial_call_latency |
|---|---:|
| /search | 266 |
| /login | 200 |

## Why the earlier answer was wrong

The earlier query used `ROUND(AVG(latency_ms))`. That rounds the average to the nearest integer, so 266.67 becomes 267.

The challenge's accepted expression is `CAST(AVG(FLOOR(latency)) AS INTEGER)`. In the challenge environment, the final integer conversion discards the remaining fractional part, so 266.67 becomes 266. This explains the one-millisecond differences in the submitted output.

## Key SQL concepts

- `TRIM()` and `RTRIM()`: clean endpoint text.
- `FLOOR()`: discard the fractional part of non-negative latency values.
- `ROW_NUMBER()`: rank rows within groups.
- `PARTITION BY`: create an independent ranking sequence for each user-endpoint pair.
- `ORDER BY` inside the window: determine which call is first.
- `WHERE rn = 1`: keep only first calls.
- `AVG()` and `GROUP BY`: calculate one average per endpoint.
- `CAST(... AS INTEGER)`: convert the average to the integer format expected by the challenge.
- `ORDER BY ... DESC`: show the highest average first.

## Important performance note

The prompt states the table has 400 million rows. A window function over the full table can be expensive because the database may need to scan and sort a very large amount of data. Actual performance depends on the database, indexes, data distribution, partitioning, and execution plan. Do not claim a fixed time complexity or assume an index will eliminate the ranking work. For production-scale use, inspect the query plan and benchmark on representative data.

## Assumptions and caveats

- Latencies are non-negative, as expected for elapsed time. For negative values, `FLOOR` and truncation toward zero differ.
- The supplied accepted solution orders only by `call_time`. If two calls for the same user and normalized endpoint have identical timestamps, the selected row may be nondeterministic unless a tie-breaker such as `call_id` is added. The challenge does not specify a tie rule.
- Integer-cast behavior varies by SQL dialect. The expression above is retained because it matches the challenge's provided solution and expected output.
