"""
Core Python interview exercises for Data Engineering.
Implement each function. Do not use pandas unless a problem explicitly asks for it.
"""

# 1. Frequency count
# Input: ["a", "b", "a", "c", "b", "a"]
# Expected: {"a": 3, "b": 2, "c": 1}
def count_frequencies(items):
    # TODO: Return a dictionary containing each item's frequency.
    raise NotImplementedError


# 2. Find duplicates
# Input: [10, 20, 10, 30, 20, 40]
# Expected: [10, 20] (preserve first-seen order)
def find_duplicates(items):
    # TODO: Return each duplicated value once, in first-seen order.
    raise NotImplementedError


# 3. Second-largest distinct number
# Input: [4, 1, 9, 9, 7]
# Expected: 7
# Decide and document what happens when fewer than two distinct values exist.
def second_largest(numbers):
    # TODO
    raise NotImplementedError


# 4. Flatten nested JSON-like data
# Input: {"customer": {"id": 7, "address": {"city": "Mohali"}}}
# Expected: {"customer.id": 7, "customer.address.city": "Mohali"}
def flatten_dict(data):
    # TODO: Flatten nested dictionaries using dot-separated keys.
    raise NotImplementedError


# 5. Group records by key
# Input: [{"city": "A"}, {"city": "B"}, {"city": "A"}]
# Expected: {"A": [first_record, third_record], "B": [second_record]}
def group_by(records, key):
    # TODO: Group dictionaries by the requested field.
    raise NotImplementedError


# 6. Merge two sorted lists
# Input: [1, 4, 8], [2, 3, 9]
# Expected: [1, 2, 3, 4, 8, 9]
# Target: O(n + m) time.
def merge_sorted_lists(left, right):
    # TODO
    raise NotImplementedError


# 7. Top K frequent values
# Input: ["sql", "python", "sql", "spark", "python", "sql"], k=2
# Expected: ["sql", "python"] (define tie-breaking behaviour)
def top_k_frequent(items, k):
    # TODO
    raise NotImplementedError


# 8. Remove duplicates from records using a business key
# Input: records may contain repeated transaction_id values.
# Keep the latest record by updated_at; define behaviour for equal timestamps.
def deduplicate_records(records, key, timestamp_key):
    # TODO
    raise NotImplementedError
