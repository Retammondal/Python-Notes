import bisect

# ==================================================
# BINARY SEARCH: CONCEPTS & 3 CORE APPROACHES
# ==================================================
# 1. THEORY, POINTERS & MIDPOINT INTUITION
# Binary Search is a searching technique used ONLY on a sorted collection.
# It checks the middle element and eliminates half of the remaining search
# space on every step.
#
# Complexity:
#   - Time Complexity  : O(log n)  (search space halves each iteration)
#   - Space Complexity : O(1)      (only 3 integer pointers used)
#
# The 3 Pointers:
#   - left  -> Beginning of current search area
#   - right -> End of current search area
#   - mid   -> (left + right) // 2   [Floor division rounds down]
#
# Midpoint Behavior (Example Indices: 0  1  2  3  4  5):
#   - Odd elements between left & right  (1 & 5) -> exact middle    (3)
#   - Even elements between left & right (1 & 4) -> lower/1st mid   (2)
#   - Consecutive pointers               (1 & 2) -> left pointer    (1)
#   - Same pointer (left == right)       (2 & 2) -> that index      (2)
#
# Overflow Note:
#   - In Python, integers have arbitrary precision, so (left + right) // 2 is safe.
#   - In fixed-width languages (C++/Java), write: left + (right - left) // 2
#
# Loop Condition Difference:
#   - `while left <= right:` (Closed interval [left, right])
#       Checks the final element when left == right; stops when left > right
#       (search space is completely empty).
#   - `while left < right:`  (Half-open interval [left, right))
#       Shrinks the window until left == right, stopping right at the single
#       converged answer index (no separate check inside the loop).


# --------------------------------------------------
# 2. CLASSIC BINARY SEARCH (EXACT MATCH)
# Goal: Find the index of `target`. If not found, return -1.
#
# * Limitation:
#   - If duplicates exist, it returns ANY matching index — not necessarily
#     the first or last occurrence.
#
# Problem: Find whether 30 exists in arr = [10, 20, 20, 20, 30, 50].
#          Return its index if found, otherwise -1.
#          Try with: target = 30 (exists), 25 (missing), 40 (missing).

def binary_search(nums, target):
    left = 0                                    # Start at first index
    right = len(nums) - 1                       # Last valid index (closed window [left, right])

    while left <= right:                       
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid                         
        elif nums[mid] < target:
            left = mid + 1                     
        else:
            right = mid - 1                    

    return -1                                  

arr1 = [10, 20, 20, 20, 30, 50]

print(binary_search(arr1, 30)) # Output: 4
print(binary_search(arr1, 25)) # Output: -1 (missing, between 20 and 30)
print(binary_search(arr1, 40)) # Output: -1 (missing, between 30 and 50)


# --------------------------------------------------
# 3. LOWER BOUND (FIRST INDEX >= target)
# Goal: Find the FIRST index where nums[i] >= target.
#       Equivalently, the earliest index where `target` can be inserted
#       while keeping the list sorted.
#
# Why Classic Binary Search Fails Here:
#   - With multiple 20s or 30s, classic search stops at the first matching
#     `mid` it hits, which may not be the leftmost occurrence.
#
# Key Differences from Classic:
#   - `right = len(nums)` (NOT len - 1!), because if all elements are < target,
#     the valid insertion index is `len(nums)` (right after the last element).
#   - `right = mid` (NOT mid - 1!), because when nums[mid] >= target, `mid`
#     itself could be the first valid index, so we keep it in the window.
#
# Problem: Find the first occurrence of 20 in arr = [10, 20, 20, 20, 30, 30, 50],
#          or the index where 25 should be inserted.
#          Try with: target = 25 (missing), 20 (duplicates), 60 (past end).

def lower_bound_binary(nums, target):
    left = 0                                    # Start of half-open window [left, right)
    right = len(nums)                           # One past the last index (possible insertion point)

    while left < right:                         # Stops when left == right (answer converged)
        mid = (left + right) // 2
        if nums[mid] < target:
            left = mid + 1                      # Strictly smaller than target -> skip mid
        else:
            right = mid                         # nums[mid] >= target -> mid is a candidate; keep it

    return left                

arr2 = [10, 20, 20, 20, 30, 30, 50]

print(lower_bound_binary(arr2, 25))             # Output: 4 (insertion point; nums[4] is 30)                              
print(lower_bound_binary(arr2, 20))             # Output: 1 (first occurrence of 20)
print(lower_bound_binary(arr2, 60))             # Output: 7 (len(arr2), past the end)
                               

# Tip: Checking if `target` actually exists using Lower Bound:
idx = lower_bound_binary(arr2, 25)
exists = idx < len(arr2) and arr2[idx] == 25
print(exists)                  # Output: False (guards against idx == len(nums))


# --------------------------------------------------
# 4. UPPER BOUND (FIRST INDEX > target)
# Goal: Find the FIRST index where nums[i] > target (strictly greater).
#
# Only 1 Character Changes from Lower Bound:
#   - Lower Bound: `if nums[mid] <  target:` -> stops at first element >= target
#   - Upper Bound: `if nums[mid] <= target:` -> skips duplicates; stops after them
#
# Problem: Find how many times 20 appears in arr = [10, 20, 20, 20, 30, 50],
#          or find the last occurrence of 20.
#          Try with: target = 20 and target = 50 (last element).

def upper_bound_binary(nums, target):
    left = 0                                # Start of half-open window [left, right)
    right = len(nums)                       # One past the last index

    while left < right:       
        mid = (left + right) // 2
        if nums[mid] <= target:
            left = mid + 1                  # Equal or smaller -> push past duplicates & mid
        else:
            right = mid                     # nums[mid] > target -> mid is a candidate; keep it

    return left                

print(upper_bound_binary(arr1, 20))         # Output: 4 (first element > 20 is 30 at index 4)                               
print(upper_bound_binary(arr1, 20) - 1)     # Output: 3 (last occurrence index of 20)                               
print(upper_bound_binary(arr1, 50))         # Output: 6 (len(arr1), past last element 50)                               
print(upper_bound_binary(arr1, 50) - 1)     # Output: 5 (last occurrence index of 50)
                               
print(upper_bound_binary(arr1, 20) - lower_bound_binary(arr1, 20))
                                            # Output: 4 - 1 = 3 (total frequency of 20)

# Safe Last Occurrence Check (when target might NOT exist in the array):
def last_occurrence(nums, target):
    ub = upper_bound_binary(nums, target)
    if ub > 0 and nums[ub - 1] == target:
        return ub - 1          # Exists -> return exact last index
    return -1                  # Target not present in nums

print(last_occurrence(arr1, 25))
                               # Output: -1 (avoids blindly returning index 3!)


# --------------------------------------------------
# 5. QUICK COMPARISON & PYTHON BUILT-IN (`bisect`)
#
# | Approach     | Finds             | Loop        | right Init | Condition     | Python Built-in      |
# |--------------|-------------------|-------------|------------|---------------|----------------------|
# | Classic      | Any match (or -1) | left<=right | len(n) - 1 | nums[mid] ==  | (manual)             |
# | Lower Bound  | First index >= t  | left<right  | len(n)     | nums[mid] < t | bisect.bisect_left() |
# | Upper Bound  | First index >  t  | left<right  | len(n)     | nums[mid] <=t | bisect.bisect_right()|

arr2 = [10, 20, 20, 20, 30, 30, 50]
print(bisect.bisect_left(arr2, 20))         # Output: 1 (identical to lower_bound_binary)
print(bisect.bisect_left(arr2, 25))
                               
print(bisect.bisect_right(arr1, 20))        # Output: 4 (identical to upper_bound_binary)
                               