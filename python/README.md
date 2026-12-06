# Python Coding Practice for Data Engineering Interviews

A practical problem set for Python-focused Data Engineer technical rounds. These are interview-style exercises, not a claim that every company asks these exact questions.

## How to practise

1. Read the problem and clarify assumptions.
2. Implement the function without copying a solution.
3. Test normal, empty, duplicate, malformed and boundary inputs.
4. State time and space complexity.
5. Explain how the solution would behave on a large dataset or in a production pipeline.

## Problem map

| File | Focus | Problems |
|---|---|---:|
| [01_core_python.py](01_core_python.py) | Strings, lists, dictionaries, sets, algorithms | 8 |
| [02_files_json_csv.py](02_files_json_csv.py) | Files, CSV, JSON, data validation | 7 |
| [03_api_database.py](03_api_database.py) | API pagination, retries, database batching | 6 |
| [04_etl_pipeline.py](04_etl_pipeline.py) | ETL, deduplication, incremental loads, reconciliation | 7 |
| [05_streaming_performance.py](05_streaming_performance.py) | Generators, streaming, memory and concurrency concepts | 6 |

## Completion rule

Do not mark a problem done just because the code runs once. A problem is complete when:
- The implementation works for the sample and edge cases.
- You can explain the approach and complexity.
- You can explain failure handling and data correctness.
- You can adapt it to a realistic data-engineering pipeline.

Solutions are intentionally not included in the starter files. Add your own implementation below each TODO, or create a separate `solutions/` directory when you are ready to preserve attempts and solutions separately.
