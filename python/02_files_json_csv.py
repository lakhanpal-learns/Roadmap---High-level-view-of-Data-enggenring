"""
File and data-format exercises.
Use the standard library unless a task explicitly requires another package.
"""

# 1. Read a large CSV in chunks
# Write a function that reads a CSV without loading the entire file into memory.
# Yield batches of dictionaries; handle a header and configurable batch size.
def read_csv_in_chunks(file_path, batch_size=1000):
    # TODO: Implement as a generator using csv.DictReader.
    raise NotImplementedError


# 2. Merge multiple CSV files
# Merge files with the same header into one output file.
# Decide how to handle a missing file or mismatched columns.
def merge_csv_files(input_paths, output_path):
    # TODO
    raise NotImplementedError


# 3. Process JSON Lines (NDJSON)
# Read one JSON object per line and yield valid records.
# Do not let one malformed line stop the entire file; report its line number.
def read_jsonl(file_path):
    # TODO
    raise NotImplementedError


# 4. Validate incoming transaction records
# Required: transaction_id, amount, event_timestamp.
# amount must be numeric and non-negative; timestamp must be parseable.
# Return (valid_records, rejected_records_with_reason).
def validate_transactions(records):
    # TODO
    raise NotImplementedError


# 5. Convert nested JSON into flat records
# Convert a list of customer objects with nested address data into tabular rows.
def normalize_customers(customers):
    # TODO
    raise NotImplementedError


# 6. Calculate file-level data quality metrics
# Return row count, valid count, rejected count and rejection percentage.
def quality_summary(valid_records, rejected_records):
    # TODO: Define behaviour for zero input rows.
    raise NotImplementedError


# 7. Detect schema drift
# Compare expected column names with columns found in a CSV header.
# Return missing and unexpected columns separately.
def detect_schema_drift(expected_columns, actual_columns):
    # TODO
    raise NotImplementedError
