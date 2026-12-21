import bisect

# ==================================================
# BINARY SEARCH: CONCEPTS, 3 CORE APPROACHES & PATTERNS
# ==================================================
# 1. THEORY, POINTERS & MIDPOINT INTUITION
# Binary Search is a searching technique used ONLY on a sorted collection
# (or a monotonic search space where condition flips False -> True).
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
# Limitation:
#   - If duplicates exist, it returns ANY matching index — not necessarily
#     the first or last occurrence.

def binary_search(nums, target):
    left = 0
    right = len(nums) - 1                       # Closed window [left, right]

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

print(binary_search(arr1, 30))                  # 4
print(binary_search(arr1, 25))                  # -1
print(binary_search(arr1, 40))                  # -1


# --------------------------------------------------
# 3. LOWER BOUND (FIRST INDEX >= target)
# Goal: Find the FIRST index where nums[i] >= target.
#       Equivalently, the earliest index where `target` can be inserted
#       while keeping the list sorted.
#
# Key Differences from Classic:
#   - `right = len(nums)` (NOT len - 1!), because if all elements < target,
#     the valid insertion index is `len(nums)`.
#   - `right = mid` (NOT mid - 1!), because nums[mid] >= target means `mid`
#     itself could be the first valid index.

def lower_bound_binary(nums, target):
    left = 0
    right = len(nums)                           # Half-open window [left, right)

    while left < right:
        mid = (left + right) // 2
        if nums[mid] < target:
            left = mid + 1                      # Strictly smaller -> skip mid
        else:
            right = mid                         # Candidate -> keep mid

    return left

arr2 = [10, 20, 20, 20, 30, 30, 50]

print(lower_bound_binary(arr2, 25))             # 4  (nums[4] is 30)
print(lower_bound_binary(arr2, 20))             # 1  (first occurrence of 20)
print(lower_bound_binary(arr2, 60))             # 7  (past the end)

# Check if `target` actually exists using Lower Bound
idx = lower_bound_binary(arr2, 25)
exists = idx < len(arr2) and arr2[idx] == 25
print(exists)                                   # False


# --------------------------------------------------
# 4. UPPER BOUND (FIRST INDEX > target)
# Goal: Find the FIRST index where nums[i] > target (strictly greater).
#
# Only 1 Character Changes from Lower Bound:
#   - Lower Bound: `if nums[mid] <  target:` -> stops at first element >= target
#   - Upper Bound: `if nums[mid] <= target:` -> skips duplicates; stops after them

def upper_bound_binary(nums, target):
    left = 0
    right = len(nums)

    while left < right:
        mid = (left + right) // 2
        if nums[mid] <= target:
            left = mid + 1                      # Equal or smaller -> skip duplicates
        else:
            right = mid                         # Strictly greater -> keep mid

    return left

print(upper_bound_binary(arr1, 20))             # 4  (first element > 20 is 30)
print(upper_bound_binary(arr1, 20) - 1)         # 3  (last occurrence of 20)
print(upper_bound_binary(arr1, 50))             # 6  (len(arr1))
print(upper_bound_binary(arr1, 50) - 1)         # 5  (last occurrence of 50)
print(upper_bound_binary(arr1, 20) - lower_bound_binary(arr1, 20))  # 3  (frequency of 20)

# Safe Last Occurrence Check (guards against missing target)
def last_occurrence(nums, target):
    ub = upper_bound_binary(nums, target)
    if ub > 0 and nums[ub - 1] == target:
        return ub - 1
    return -1

print(last_occurrence(arr1, 25))                # -1


# --------------------------------------------------
# 5. QUICK COMPARISON & PYTHON BUILT-IN (`bisect`)
#
# | Approach     | Finds             | Loop        | right Init | Condition     | Python Built-in      |
# |--------------|-------------------|-------------|------------|---------------|----------------------|
# | Classic      | Any match (or -1) | left<=right | len(n) - 1 | nums[mid] ==  | (manual)             |
# | Lower Bound  | First index >= t  | left<right  | len(n)     | nums[mid] < t | bisect.bisect_left() |
# | Upper Bound  | First index >  t  | left<right  | len(n)     | nums[mid] <=t | bisect.bisect_right()|

print(bisect.bisect_left(arr2, 20))             # 1
print(bisect.bisect_left(arr2, 25))             # 4
print(bisect.bisect_right(arr1, 20))            # 4


# ==================================================
# 6. IMPORTANT BINARY SEARCH QUESTION PATTERNS
# ==================================================

print("-----------------------1------------------------")
# -----------------------------------------------------------------
# PATTERN A: FIRST & LAST POSITION OF TARGET 
# -----------------------------------------------------------------
# Method 1 : Create Custom Functions..
# Find lower Boundary; then upper boundary
def search_range(arr,target):
    def lower_bound(arr,target):
        left = 0
        right = len(arr)
        while left < right:
            mid = (left + right) // 2
            if arr[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left if arr[left] == target else -1

    def upper_bound(arr,target):
        left = 0
        right = len(arr)
        while left < right:
            mid = (left+right) // 2
            if arr[mid] <= target:
                left = mid + 1
            else:
                right = mid
        return left-1 if arr[left-1] == target else -1    
    return lower_bound(arr,target), upper_bound(arr,target)

print(search_range([5, 7, 7, 8, 8, 10], 8))     # [3, 4]
print(search_range([5, 7, 7, 8, 8, 10], 6))     # [-1, -1]
# -------------------------------------------------------
# Method 2 : Use pre-built systems
# * Problem : 
# bisect.bisect_left --> first occurance of element >= target; if not present last index
# bisect.bisect_right --> first occurance of element > target
def search_range(arr,target):
    lb = bisect.bisect_left(arr,target)
    if lb == len(arr) or arr[lb] != target:
        return [-1,-1]
    ub = bisect.bisect_right(arr,target)
    return [lb,ub-1]

print(search_range([5, 7, 7, 8, 8, 10], 8))     # [3, 4]
print(search_range([5, 7, 7, 8, 8, 10], 6))     # [-1, -1]


####################################################################################
# --------------------------------------------------
# PATTERN B: SEARCH IN ROTATED SORTED ARRAY (LeetCode 33)
# Core Idea: At every step, AT LEAST ONE half (left or right) is always sorted.
# Check which half is sorted, then check if `target` lies inside that sorted half.
def search_rotated(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid

        # Left half [left..mid] is sorted
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        # Right half [mid..right] is sorted
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1

print(search_rotated([4, 5, 6, 7, 0, 1, 2], 0)) # 4


# --------------------------------------------------
# PATTERN C: FIND MINIMUM IN ROTATED SORTED ARRAY (LeetCode 153)
# Compare nums[mid] with nums[right] (NOT left):
#   - nums[mid] > nums[right] -> minimum is strictly in right half (left = mid + 1)
#   - nums[mid] <= nums[right] -> mid could be the minimum (right = mid)
def find_min_rotated(nums):
    left, right = 0, len(nums) - 1

    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid

    return nums[left]

print(find_min_rotated([4, 5, 6, 7, 0, 1, 2]))  # 0


# --------------------------------------------------
# PATTERN D: FIND PEAK ELEMENT (LeetCode 162)
# Compare mid with mid + 1 (slope direction):
#   - Rising slope  (nums[mid] < nums[mid + 1]) -> peak exists to the right
#   - Falling slope (nums[mid] > nums[mid + 1]) -> peak is at mid or to the left
def find_peak_element(nums):
    left, right = 0, len(nums) - 1

    while left < right:
        mid = (left + right) // 2
        if nums[mid] < nums[mid + 1]:
            left = mid + 1
        else:
            right = mid

    return left

print(find_peak_element([1, 2, 1, 3, 5, 6, 4])) # 5  (nums[5] = 6)


# --------------------------------------------------
# PATTERN E: BINARY SEARCH ON ANSWER (e.g., Integer Square Root / Koko Eating Bananas)
# Instead of searching array indices, binary search the ANSWER RANGE [low, high]
# whenever a condition flips monotonically from False -> True.
def my_sqrt(x):
    left, right = 0, x
    ans = 0

    while left <= right:
        mid = (left + right) // 2
        if mid * mid <= x:
            ans = mid                           # Valid candidate; try larger
            left = mid + 1
        else:
            right = mid - 1                     # Too large; shrink right

    return ans

print(my_sqrt(10))                              # 3
print(my_sqrt(16))                              # 4


# --------------------------------------------------
# PATTERN F: SEARCH IN 2D SORTED MATRIX (LeetCode 74)
# Treat an m x n sorted matrix as a flattened 1D sorted array of size m * n:
#   - row = mid // cols
#   - col = mid % cols
def search_matrix(matrix, target):
    rows, cols = len(matrix), len(matrix[0])
    left, right = 0, rows * cols - 1

    while left <= right:
        mid = (left + right) // 2
        val = matrix[mid // cols][mid % cols]
        if val == target:
            return True
        elif val < target:
            left = mid + 1
        else:
            right = mid - 1

    return False

mat = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
print(search_matrix(mat, 16))                   # True
print(search_matrix(mat, 13))                   # False
