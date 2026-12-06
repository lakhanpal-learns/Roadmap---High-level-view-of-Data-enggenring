# First Contact — Uber (SQL)

## Problem

Given an `api_calls` table, report each normalized endpoint's average first-contact latency, rounded to the nearest millisecond, ordered from slowest to fastest.

A first contact means the first API call made by a visitor to a particular endpoint. A visitor is identified by `user_id`; all calls where `user_id IS NULL` belong to the same anonymous visitor.

Endpoint spellings with surrounding spaces or trailing slashes must be treated as the same endpoint.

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

## SQL solution (PostgreSQL)

```sql
WITH normalized_calls AS (
    SELECT
        call_id,
        user_id,
        RTRIM(TRIM(endpoint), '/') AS normalized_endpoint,
        latency,
        call_time
    FROM api_calls
),
ranked_calls AS (
    SELECT
        call_id,
        user_id,
        normalized_endpoint,
        latency,
        ROW_NUMBER() OVER (
            PARTITION BY user_id, normalized_endpoint
            ORDER BY call_time, call_id
        ) AS rn
    FROM normalized_calls
),
first_calls AS (
    SELECT
        normalized_endpoint,
        TRUNC(latency) AS latency_ms
    FROM ranked_calls
    WHERE rn = 1
)
SELECT
    normalized_endpoint AS endpoint,
    ROUND(AVG(latency_ms))::INTEGER AS avg_initial_call_latency
FROM first_calls
GROUP BY normalized_endpoint
ORDER BY avg_initial_call_latency DESC, endpoint;
```

## How the solution works

### 1. Normalize endpoint spellings

`TRIM(endpoint)` removes spaces from the beginning and end.

`RTRIM(..., '/')` removes trailing slash characters.

For example, `' /api/v1/search/ '` becomes `'/api/v1/search'`.

### 2. Rank calls per visitor and endpoint

`ROW_NUMBER()` assigns 1, 2, 3, ... within each partition.

`PARTITION BY user_id, normalized_endpoint` starts a separate sequence for each user-endpoint pair. SQL places NULL user IDs in the same partition for a given endpoint, so all anonymous calls to that endpoint are treated as one visitor.

`ORDER BY call_time, call_id` puts the earliest call first. The call_id is a deterministic tie-breaker if timestamps are equal; the problem does not specify a tie rule.

### 3. Keep only first contacts

`WHERE rn = 1` retains the first call in each user-endpoint partition.

### 4. Drop fractional milliseconds, then average

`TRUNC(latency)` removes the fractional part of each selected latency before averaging. This is important: casting a numeric value to an integer can round it, which would not meet the requirement to drop fractional digits.

Then `AVG()` calculates the average first-contact latency for each endpoint, and `ROUND(...)` rounds that average to the nearest whole millisecond.

### 5. Group and sort

`GROUP BY normalized_endpoint` produces one row per normalized endpoint.

`ORDER BY avg_initial_call_latency DESC` puts the slowest endpoint first. Endpoint is used as a secondary sort for deterministic ordering when averages tie.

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

Notice that:
- Calls 1 and 2 are the same user and normalized endpoint; keep call 1.
- Calls 5 and 6 both have NULL user IDs and the same normalized endpoint; they form one anonymous visitor, so keep call 5.
- User 10's `/login` call is a separate endpoint partition, so it is also kept.

### After filtering to rn = 1 and truncating latency

| endpoint | first-contact latency values |
|---|---|
| /search | 300, 400, 100 |
| /login | 200 |

### Final averages

- `/search`: (300 + 400 + 100) / 3 = 266.67, rounded to **267**
- `/login`: 200 / 1 = **200**

| endpoint | avg_initial_call_latency |
|---|---:|
| /search | 267 |
| /login | 200 |

## Key SQL concepts

- `TRIM()` and `RTRIM()`: clean endpoint text.
- `ROW_NUMBER()`: rank rows within groups.
- `PARTITION BY`: create an independent ranking sequence for each user-endpoint pair.
- `ORDER BY` inside the window: determine which call is first.
- `TRUNC()`: discard fractional milliseconds before averaging.
- `AVG()` and `GROUP BY`: calculate one average per endpoint.
- `ROUND()`: round the final average.
- `ORDER BY ... DESC`: show the highest average first.

## Important performance note

The prompt states the table has 400 million rows. A window function over the full table can be expensive because the database may need to scan and sort a very large amount of data. Actual performance depends on the database, indexes, data distribution, partitioning, and execution plan. Do not claim a fixed time complexity or assume an index will eliminate the ranking work. For production-scale use, inspect `EXPLAIN (ANALYZE, BUFFERS)` on an appropriately sized test and consider maintained/partitioned analytics data if this report is run repeatedly.

## Assumptions

- PostgreSQL syntax is used.
- Latencies are non-negative, as expected for elapsed time.
- If two calls for the same user and normalized endpoint have identical timestamps, the smaller `call_id` is selected as a deterministic tie-breaker. The question itself does not define how timestamp ties should be resolved.
