# ============================================================
# METHOD: PREFIX SUM + HASH MAP (FREQUENCY COUNTING)
# ============================================================
# PURPOSE:
#   Efficiently count/find continuous subarrays based on their sum.
#
# CORE IDEA:
#   Instead of calculating every subarray sum separately, use the difference between two prefix sums.
#
#   Formula:
#   Prefix Sum => Sum of all elements till current index
#      Current Prefix Sum - Previous Prefix Sum = Target
#   => Previous Prefix Sum = Current Prefix Sum - Target
#
# 1. HOW PREFIX SUM WORKS
# -----------------------
#   nums = [2, 1, 3, 2]
#   Index:       0   1   2   3
#   Numbers:     2   1   3   2
#   Prefix Sum:  2   3   6   8
#
#   Subarray [1, 3] has sum 4 -> (Prefix sum 6) - (Prefix sum 2) = 4
#
# 2. WHY HASH MAP?
# ----------------
#   Key   = Prefix sum encountered so far
#   Value = Number of times that prefix sum occurred
#   Initialize with `{0: 1}` because a valid subarray can start from index 0.
#
# 3. GENERAL LOGIC
# ----------------
#   1. Initialize `prefix_counts = {0: 1}`, `current_sum = 0`, `count = 0`
#   2. Traverse each number:
#        a. `current_sum += num`
#        b. Look up `current_sum - target` and add its frequency to `count`
#        c. Increment frequency of `current_sum` in `prefix_counts`
#   3. IMPORTANT: Always search BEFORE storing the current prefix sum!
#
# 4. COMMON MISTAKES / KEY RULES
# ------------------------------
#   - Works with positive, negative, and zero values (unlike sliding window).
#   - Do NOT forget `{0: 1}`.
#   - Store frequencies (counts), not just True/False.
#   - Search BEFORE updating `prefix_counts[current_sum]`.
#   - Applies to CONTIGUOUS subarrays only, not subsequences.
# ============================================================


# ------------------------------------------------------------
# PATTERN 1: COUNT SUBARRAYS WITH SUM = TARGET
# ------------------------------------------------------------
def count_subarrays(arr,target):
    curr_prefix_sum = 0
    hash_map = {0:1}
    count = 0
    # Current Prefix sum - previous prefix sum = Target
    for num in arr:
        curr_prefix_sum += num
        prev_prefix_sum = curr_prefix_sum - target
        if prev_prefix_sum in hash_map:                 # curr_prefix_sum-target = prev_prefix_sum
            count += hash_map[prev_prefix_sum]          # then only current subarray passed for validity
                                                        # Why the frequency is important...if two has same prev_suffix_sum 
                                                        # -- 2 subarray can give same target
        hash_map[curr_prefix_sum] = hash_map.get(curr_prefix_sum, 0) + 1
    return count


print(count_subarrays([2, 1, 3, 2], 4))                  # 1  -> [1, 3]
print(count_subarrays([1, 2, 3], 3))                     # 2  -> [1, 2], [3]
print(count_subarrays([1, -1, 0], 0))                    # 3  -> [1, -1], [0], [1, -1, 0]

# ------------------------------------------------------------
# PATTERN 2: CHECK IF SUBARRAY WITH SUM = TARGET EXISTS
# ------------------------------------------------------------
# Method 1 : As we are aheading with storing Prefix Sum Count
def has_subarray_sum(arr,target):
    curr_sum = 0
    prev_sum_count = {0:1}
    for num in arr:
        curr_sum += num
        prev_sum = curr_sum - target
        if prev_sum in prev_sum_count:
            return True
        prev_sum_count[curr_sum] = prev_sum_count.get(curr_sum, 0) + 1
    return False

print(has_subarray_sum([2, 1, 3, 2], 4))                 # True

# ----------------------------------------------------
# * Method 2 : 
# Without storing count we can also store only prefix sum in a Set
def has_subarray_sum(arr,target):
    prev_sum_seen = {0}                 # * Has to initialize with 0
    curr_sum = 0
    for num in arr:
        curr_sum += num
        prev_sum = curr_sum - target
        if prev_sum in prev_sum_seen:
            return True
        prev_sum_seen.add(curr_sum)
    return False
print(has_subarray_sum([2, 1, 3, 2], 4))                 # True


#########################################################################################


# ------------------------------------------------------------
# PATTERN 3: SUBARRAYS WITH SUM DIVISIBLE BY K
# ------------------------------------------------------------
# Matching remainders (`prefix_sum % k`) indicate subarray sum divisible by k.
def count_divisible_by_k(nums, k):
    rem_counts = {0: 1}
    current_sum = 0
    count = 0

    for num in nums:
        current_sum += num
        rem = current_sum % k                            # In Python, % is always non-negative for k > 0
        count += rem_counts.get(rem, 0)
        rem_counts[rem] = rem_counts.get(rem, 0) + 1

    return count


print(count_divisible_by_k([4, 5, 0, -2, -3, 1], 5))     # 7


# ------------------------------------------------------------
# PATTERN 4: COUNT SUBARRAYS WITH EQUAL 0s AND 1s
# ------------------------------------------------------------
# Convert 0 -> -1 and 1 -> +1, then count subarrays with sum = 0.
def count_equal_0s_1s(nums):
    prefix_counts = {0: 1}
    current_sum = 0
    count = 0

    for num in nums:
        current_sum += 1 if num == 1 else -1
        count += prefix_counts.get(current_sum, 0)
        prefix_counts[current_sum] = prefix_counts.get(current_sum, 0) + 1

    return count


print(count_equal_0s_1s([0, 1, 0, 1]))                   # 4


# ------------------------------------------------------------
# PATTERN 5: COUNT SUBARRAYS WITH XOR = TARGET
# ------------------------------------------------------------
# Formula: prev_xor = current_xor ^ target
def count_subarrays_xor(nums, target):
    xor_counts = {0: 1}
    current_xor = 0
    count = 0

    for num in nums:
        current_xor ^= num
        count += xor_counts.get(current_xor ^ target, 0)
        xor_counts[current_xor] = xor_counts.get(current_xor, 0) + 1

    return count


print(count_subarrays_xor([4, 2, 2, 6, 4], 6))           # 4