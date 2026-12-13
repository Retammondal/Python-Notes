print("----------------------13-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a binary array,
# find the maximum length of a contiguous subarray containing an equal number of zeroes and ones.
#
# Input:  [0, 1, 0, 0, 1, 1, 0]
# Output: 4
# --------------------------------------------------------------------------------------------
# ! ❌ Wrong Method : Sliding Window
# ** Why it failed ?
# Sliding window needs a condition that changes in one direction.
# Equal counts can become valid or invalid after either adding or removing a character,
# so the condition is not predictable (not monotonic).
def max_subarray(arr):
    left = 0
    freq = {0 : 0, 1: 0}
    max_len = 0
    for right,num in enumerate(arr):
        freq[num] += 1
        while freq[0] == freq[1]:
            max_len = max(max_len, right-left+1)
            # print(arr[left:right+1])
            freq[arr[left]] -= 1
            left += 1
    return max_len
print(max_subarray([0, 1, 0, 0, 1, 1, 0]))

# ----------------------------------------------------
# Treat every 0 as -1 and every 1 as +1. A subarray has equal 0s and 1s if and only 
# if its sum is 0—meaning the running prefix_sum before the subarray equals the running prefix_sum 
# at the end of it. Store only the earliest index where each prefix_sum appears:
def max_subarray(arr):
    first_seen = {0: -1}
    prefix_sum = 0
    max_len = 0

    for i, num in enumerate(arr):
        prefix_sum += 1 if num == 1 else -1
        if prefix_sum in first_seen:
            max_len = max(max_len, i - first_seen[prefix_sum])
        else:
            first_seen[prefix_sum] = i
        print(first_seen)
        print(prefix_sum)

    return max_len
print(max_subarray([0, 1, 0, 0, 1, 1, 0]))

print("----------------------14-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array, find the next greater element for every element.
# The next greater element is the first element to the right that is greater than the current element.
# If no greater element exists, return -1.
#
# Input:  [4, 5, 2, 10, 8]
# Output: [5, 10, 10, -1, -1]
# --------------------------------------------------------------------------------------------
def next_greater_element(nums):

    result = [-1] * len(nums)

    stack = []

    for i in range(len(nums)):
        print(stack)

        while stack and nums[i] > nums[stack[-1]]:

            index = stack.pop()

            result[index] = nums[i]

        stack.append(i)

    return result


nums = [4, 5, 2, 10, 8]

print(next_greater_element(nums))