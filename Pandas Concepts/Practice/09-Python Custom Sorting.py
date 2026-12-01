# -----------------------------------------------------------------------------------------
# Concept : Custom Sorting with the `key` Parameter in Python (sorted & list.sort)
# -----------------------------------------------------------------------------------------
# 1. Purpose:
#    - By default, Python sorts elements directly using `<` comparisons (numbers numerically,
#      strings lexicographically by ASCII/Unicode).
#    - The `key` parameter accepts a single-argument function (callable) that transforms
#      each element into a temporary "proxy value" used ONLY for comparison during sorting.
#    - The original elements remain unchanged in the output!
#
# 2. Syntax:
#    - sorted(iterable, key=func, reverse=False)   -> Returns a NEW sorted list (works on any iterable)
#    - list.sort(key=func, reverse=False)          -> Sorts the list IN-PLACE and returns None
#
# 3. How `key` Executes Under the Hood (Decorate-Sort-Undecorate):
#    - Python calls `key(item)` ONCE per item (not on every comparison -> O(N) calls).
#    - Compares the returned keys instead of the raw items.
#    - Python's Timsort guarantees STABLE sorting: ties keep their original order.
#
# 4. Tuple Keys for Multi-Level / Tie-Breaker Sorting:
#    - Returning a tuple `(primary_key, secondary_key)` sorts by the first element,
#      and automatically uses the second element to break ties.
#    - Negate numeric keys (e.g., `-x[1]`) to mix ascending and descending directions!
#
# 5. Sorting Dictionaries by Value & Key (`freq.items()`):
#    - Calling `freq.items()` yields `(key, value)` pairs -> `x[0]` is key, `x[1]` is value/count.
#    - `key=lambda x: (-x[1], x[0])` sorts by:
#        1st -> `-x[1]` : Highest frequency/value FIRST (descending via negation).
#        2nd -> `x[0]`  : Alphabetical / smallest key FIRST on frequency ties (ascending).
# -----------------------------------------------------------------------------------------

from operator import itemgetter
print("--------------------Pattern 1--------------------------")
# -----------------------------------------------------------------------------------------
# Pattern 1: Built-in Functions as Keys (No lambda needed!)
# -----------------------------------------------------------------------------------------
words = ["banana", "pie", "Washington", "apple"]

# Sort by string length
by_length = sorted(words, key=len)
print("Sorted by length:", by_length)               # ['pie', 'apple', 'banana', 'Washington']

# Case-insensitive alphabetical sort (avoids uppercase 'W' coming before lowercase 'a')
case_insensitive = sorted(words, key=str.lower)
print("Case-insensitive:", case_insensitive)        # ['apple', 'banana', 'pie', 'Washington']


print("--------------------Pattern 2--------------------------")
# -----------------------------------------------------------------------------------------
# Pattern 2: Sorting Frequency Dictionaries (`freq.items()`) with Tie-Breaking
# -----------------------------------------------------------------------------------------
# Classic DSA Pattern: Top K Frequent Words / Sort Characters by Frequency
freq = {"banana": 3, "apple": 3, "cherry": 1, "date": 2}

# Each element `x` from `freq.items()` is a tuple: (word, count) -> x[0] = word, x[1] = count
#                                         ->  -x[1] sorts counts descending (3 -> 2 -> 1)
#                                         ->   x[0] breaks ties alphabetically ascending ("apple" before "banana")
sorted_items = sorted(freq.items(), key=lambda x: (-x[1], x[0]))
sorted_items_dic = dict(sorted(freq.items(), key=lambda x: (-x[1], x[0])))

print(sorted_items)                         # [('apple', 3), ('banana', 3), ('date', 2), ('cherry', 1)]
print(sorted_items_dic)                     # {'apple': 3, 'banana': 3, 'date': 2, 'cherry': 1}


print("--------------------Pattern 3--------------------------")
# -----------------------------------------------------------------------------------------
# Pattern 3: Multi-Criteria Sorting on List of Dictionaries
# -----------------------------------------------------------------------------------------
students = [
    {"name": "Charlie", "marks": 85, "age": 21},
    {"name": "Alice",   "marks": 92, "age": 20},
    {"name": "Bob",     "marks": 85, "age": 19},
    {"name": "David",   "marks": 92, "age": 22},
]

# Goal: Highest marks FIRST (descending -> -s["marks"]),
#       then youngest age FIRST on ties (ascending -> s["age"]),
#       then alphabetical name (ascending -> s["name"])
leaderboard = sorted(
    students,
    key=lambda s: (-s["marks"], s["age"], s["name"])
)

print("\nLeaderboard (Marks Desc, Age Asc):")
for rank, s in enumerate(leaderboard, start=1):
    print(f"  {rank}. {s['name']} - Marks: {s['marks']}, Age: {s['age']}")


print("--------------------Pattern 4--------------------------")
# -----------------------------------------------------------------------------------------
# Pattern 4: Faster C-Level Alternative (`operator.itemgetter`)
# -----------------------------------------------------------------------------------------
# Faster than `lambda` when sorting purely ascending or purely descending without negation
pairs = [(1, 50), (3, 10), (2, 30)]

# Sort by second element (index 1) using itemgetter
sorted_pairs = sorted(pairs, key=itemgetter(1))
print("\nSorted pairs by index 1:", sorted_pairs)  # [(3, 10), (2, 30), (1, 50)]