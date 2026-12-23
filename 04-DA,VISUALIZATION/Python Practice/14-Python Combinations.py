from itertools import combinations, combinations_with_replacement, permutations

# ==============================================================================
# PYTHON BUILT-IN: itertools.combinations(iterable, r)
# ==============================================================================
# 1. PURPOSE & CORE BEHAVIOR
# - Generates all possible unique subsets of length `r` from `iterable`.
# - Order does NOT matter  -> (1, 2) and (2, 1) are the SAME combination.
# - Elements CANNOT be reused (without replacement).
# - Returns a memory-efficient iterator of tuples (convert with `list()` to view).
# - Preserves the relative order of elements from the input iterable.
#
# 2. FORMULA (Number of Combinations)
#   nCr = n! / (r! * (n - r)!)
#   e.g., n = 3, r = 2  ->  3C2 = 3! / (2! * 1!) = 3 pairs
# ==============================================================================


print("-----------------------1------------------------")
# 2. BASIC COMBINATIONS
arr = [1, 2, 3]

print(list(combinations(arr, 2)))                # [(1, 2), (1, 3), (2, 3)]
print(list(combinations(arr, 1)))                # [(1,), (2,), (3,)]
print(list(combinations(arr, 3)))                # [(1, 2, 3)]
print(list(combinations(arr, 4)))                # []  (r > len(arr) returns empty)


print("-----------------------2------------------------")
# 3. COMMON USE CASES
nums = [10, 20, 30, 40]

# Pairwise sums using combinations (avoids nested i,j loops)
pair_sums = [a+b for a,b in combinations(nums,2)]
print(pair_sums)                                 # [30, 40, 50, 50, 60, 70]
print(max(pair_sums))                            # Maximum two num addition

# Generate all possible non-empty subsest(Power Set)
subsets = []
for r in range(1,len(nums)+1):
    subsets.extend(combinations(arr,r))
print(subsets)                                   # [(1,), (2,), (3,), (1, 2), (1, 3), (2, 3), (1, 2, 3)]


# Works on strings too!
print(list(combinations("ABC", 2)))              # [('A', 'B'), ('A', 'C'), ('B', 'C')]


print("-----------------------3------------------------")
# 4. RELATED ITERTOOLS FUNCTIONS (Quick Comparison)
# - combinations()                  : Order doesn't matter | NO reuse
# - combinations_with_replacement() : Order doesn't matter | WITH reuse
# - permutations()                  : Order MATTERS        | NO reuse

print(list(combinations(arr, 2)))                  # [(1, 2), (1, 3), (2, 3)]
print(list(combinations_with_replacement(arr, 2))) # [(1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3)]
print(list(permutations(arr, 2)))                  # [(1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 2)]
