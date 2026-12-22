print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array containing 2n integers, divide the array into n pairs.
# For every pair, take the smaller number. Return the maximum possible sum of these smaller numbers.
#
# Input:
# nums = [1, 4, 3, 2]
#
# Output: 4
# --------------------------------------------------------------------------------------------
# I think if we sort it and take pairs will work 
# 1,2,3,4,5,6,7,8 --> 4 pairs
# 2n = Total number of elements.
# n = Total number of pairs.
# 2 = Number of elements in each pair.

def result(nums):
    nums.sort()
    n = len(nums)
    output = 0
    for i in range(0, n, 2):
        output += nums[i]
    return output
print(result([1, 4, 3, 2]))
print(result([1,2,3,4,5,6,7,8]))

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an integer array, count how many elements have at least one element strictly smaller than them
# and at least one element strictly greater than them.
#
# Input:
# nums = [11, 7, 2, 15]
#
# Output:
# --------------------------------------------------------------------------------------------
def checker(nums):
    minimum = min(nums)
    maximum = max(nums)
    result = [num for num in nums if minimum < num < maximum]
    return result
print(checker([11, 7, 2, 15]))

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# You are given two arrays:
# - seats: Positions of the seats.
# - students: Positions of the students.
# In one move, a student can move one position left or right.
#
# Find the minimum total number of moves required to seat every student.
#
# Input:
# seats = [3, 1, 5]
# students = [2, 7, 4]
#
# Output: 4
# --------------------------------------------------------------------------------------------
# By sorting we can get closest results
def seat_all(seats,students):
    seats.sort()
    students.sort()
    total_moves = 0
    for i in range(len(seats)):
        total_moves += abs(seats[i] - students[i])
    return total_moves
print(seat_all([3, 1, 5], [2, 7, 4]))

print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Bruteforce method i did...but method 2 is good)
# Problem: Given a sorted integer array, calculate the sum of absolute differences between each element and every other element.
#
# calculate:
# answer[i] = sum(|nums[i] - nums[j]|) for j = 0 to n - 1
#
# Input : [2,3,5]
# Output :
# --------------------------------------------------------------------------------------------
# For every element we have to calculate abs(element-rest all)
def abs_diff(arr):
    result = []
    for num in arr:
        curr_sum = 0
        for rest in arr:
            curr_sum += abs(num-rest)
        result.append(curr_sum)
    return result
print(abs_diff([2,3,5]))

# -----------------------------------------------------
# * Method 2 : Prefix Sum and Suffix Sum Array
# For each iteration if i store prefix sum and suffix sum
# [1, 4, 6, 8, 9]
# for element 6 --> 6-1+6-4+8-6+9-6 --> 6*2 - (1+4) + (8+9) - 6*2
def abs_diff(arr):
    result = []
    total_sum = sum(arr)
    prefix_sum = 0

    for i,num in enumerate(arr):
        suffix_sum = total_sum - prefix_sum - num               # num should not be included
        left_count = i
        right_count = len(arr) - i - 1

        curr_sum = (num*left_count - prefix_sum) + (suffix_sum - num*right_count)
        result.append(curr_sum)

        prefix_sum += num
    return result
print(abs_diff([2,3,5]))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string, reverse only the vowels in the string
# while keeping all other characters in their original positions.
# Vowels include a, e, i, o, u in both uppercase and lowercase.
#
# Input:
# s = "hello"
#
# Output:
# holle
# --------------------------------------------------------------------------------------------
# Method 1 :
def reverse_vowels(s):
    vowels = "aeiouAEIOU"
    s_arr = list(s)
    vowel_input = []
    position = []
    for i,ch in enumerate(s_arr):
        if ch in vowels:
            vowel_input.append(ch)
            position.append(i)
    vowel_input.reverse()
    for pos in range(len(position)):
        s_arr[position[pos]] = vowel_input[pos]

    return "".join(s_arr)
print(reverse_vowels('hello'))
print(reverse_vowels('leetcode'))

# -------------------------------------------------
# Method 2 : Two Pointer Approach
def reverse_vowels(s):
    vowels = "aeiouAEIOU"
    chars = list(s)
    i = 0
    j = len(s)-1

    while i < j:
        if chars[i] not in vowels:
            i += 1
        elif chars[j] not in vowels:
            j -= 1
        else:
            chars[i],chars[j] = chars[j], chars[i]
            i += 1
            j -= 1
    return "".join(chars)
print(reverse_vowels('hello'))
print(reverse_vowels('leetcode'))

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Good Question)
# Problem: An array is continuous if:
# - All elements are distinct.
# - The difference between the maximum and minimum elements is exactly n - 1, where n is the array length.
# In one operation, you can replace any element with any integer.
#
# Find the minimum number of operations required to make the array continuous.
#
# Input:
# nums = [4, 2, 5, 3]
#
# Output:
# --------------------------------------------------------------------------------------------
# Approach: Sorting + Sliding Window

# 1. Remove duplicates and sort the array.
# 2. Find the maximum number of existing elements we can keep.          [1,2,5,6,7,8,11,14] --> [5,6,7,8]
# 3. Use sliding window to find the largest group where:
#       nums[right] - nums[left] <= n - 1
# 4. If the difference exceeds n - 1, move left forward.
# 5. Track the maximum valid window size.                               [5,6,7,8]

# Minimum operations = n - maximum_window_size                          (8-4) = 4; 1,2,11,14 chnge karne se kaaam ho jayega

def min_operations(nums):
    n = len(nums)
    unique_nums = sorted(set(nums))
    answer = n
    
    left = 0
    for right in range(len(unique_nums)):
        # Check whether nums[right] - nums[left] <= n - 1
        while (
            left < len(unique_nums)
            and unique_nums[right] - unique_nums[left] > n-1
        ): 
            left += 1
        count = right - left + 1
        operations = n - count
        answer = min(answer, operations)
    return answer
print(min_operations([4, 2, 5, 3]))

print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: You are given an integer array and an integer k.
#
# In each round:
# - Compare the first two elements.
# - The larger element wins and remains at the front.
# - The smaller element moves to the end.
# The first element to win k consecutive rounds is the winner.
#
# Return that element.
#
# Input:
# arr = [2, 1, 3, 5, 4, 6, 7]
# k = 2
#
# Output : 5
# --------------------------------------------------------------------------------------------
# Method 1 :
def compare_elements(arr,k):
    arr = arr.copy()
    prev_max = float('-inf')
    consecutive_win = 0
    while consecutive_win < k:
        curr_max = max(arr[0], arr[1])
        curr_min = min(arr[0], arr[1])
        arr.remove(curr_min)
        arr.append(curr_min)
        # print(arr)
        if curr_max == prev_max:
            consecutive_win += 1
        else:
            prev_max = curr_max
            consecutive_win = 1
    return prev_max
        
print(compare_elements([2, 1, 3, 5, 4, 6, 7], 2))              # 5
print(compare_elements([3, 1, 2, 5, 4, 7, 6, 8, 0, -1], 3))    # 8

# ---------------------------------------------------------------
# Method 2 :
# Without changing the original array we can actually iterate through array and compare each element with winner
def compare_elements(arr,k):
    winner = arr[0]             # Assuming winner as first element
    consecutive_win = 0
    for num in arr[1:]:
        if winner > num:
            consecutive_win += 1
        else:
            winner = num
            consecutive_win = 1
        if consecutive_win == k:
            return winner
    
    return winner               # Return at the end of array...winner will be the gloabal maximum
print(compare_elements([2, 1, 3, 5, 4, 6, 7], 2))              # 5
print(compare_elements([3, 1, 2, 5, 4, 7, 6, 8, 0, -1], 3))    # 8

print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: You are given an array changed, which was created by taking an original array,
# duplicating every element by multiplying it by 2, and shuffling all the elements.
# Recover the original array. If it is impossible, return an empty list.
#
# Input:
# changed = [1, 3, 4, 2, 6, 8]
#
# Output:
# [1, 3, 4]
# --------------------------------------------------------------------------------------------
# I have to kind of sort it and check from upper
# My logic is that  sort in Lowest to highest --> for every highest -- pair with any..remove both from array
def get_original(arr):
    if len(arr) % 2 != 0:
        return []

    arr.sort()
    result = []
    while arr:
        high = arr.pop()                # Remove the highest elemenet from last
        if high % 2 != 0:               # Check if it's even or not
            return []
        
        half = high // 2
        if half in arr:
            arr.remove(half)
            result.append(half)
        else:
            return []
    return result[::-1]

print(get_original([1, 3, 4, 2, 6, 8]))
print(get_original([6, 3, 0, 1]))

# ----------------------------------------------------------------
# Method 2 : Frequence Count
from collections import Counter
def get_original(arr):
    if len(arr) % 2 != 0:
        return []
    
    freq = Counter(arr)
    result = []

    for num in sorted(arr):
        if freq[num] == 0:              # Why 0 we should give []?
            continue                    # freq[num] == 0 means the number has already been used in a valid pair.
            
        if freq[num*2] == 0:            # Case when freq not matching
            return []

        result.append(num)
        freq[num] -= 1
        freq[num*2] -= 1
    return result
print(get_original([1, 3, 4, 2, 6, 8]))
print(get_original([6, 3, 0, 1]))

print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: You are given an array that is a permutation of numbers from 0 to n - 1.
# You can divide the array into multiple chunks, sort each chunk independently, and combine them.
# Find the maximum number of chunks possible so that the final combined array is sorted.
#
# Input:
# arr = [1, 0, 2, 3, 4]
# --------------------------------------------------------------------------------------------
# Permutation of n-1 numbers...
# I have to check where it all in it's index position
# * Hint :
# Track max_seen & if max_seen = current_index ; we can get
def chunk_create(arr):
    max_seen = 0
    chunks = 0
    for i in range(len(arr)):
        max_seen = max(max_seen, arr[i])
        if max_seen == i:
            chunks += 1
    return chunks
print(chunk_create([1, 0, 2, 3, 4]))
