print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Not too difficult but my Processes was wrong)
# Problem: Given two strings, # represents a backspace that removes the previous character if one exists.
# Determine whether the final processed strings are equal.
#
# Input:
# s1 = "ab#c"
# s2 = "ad#c"
#
# Output: Yes
# --------------------------------------------------------------------------------------------
# ❌ Method 1 :
# ! Problem : Fails in these cases
# 1. Consecutive # -> STILL NOT SOLVED; gives wrong output
#    (e.g., "ab##c" -> "ac" instead of "c", "ab##" -> "a" instead of "")
# 2. Empty string "" -> Raises IndexError at s1[-1] / s2[-1]
# 3. End case # -> SOLVED by checking s[-1] != "#" (e.g., "ab#" -> "a")
def both_string_equal(s1, s2):
    updated_s1 = ""
    updated_s2 = ""
    for i in range(1,len(s1)):
        if s1[i] == "#" or s1[i-1] == "#":
            continue
        elif s1[i] != "#" :
            updated_s1 += s1[i-1]
    if s1[-1] != "#":
        updated_s1 += s1[-1]

    for i in range(1,len(s2)):
        if s2[i] == "#" or s2[i-1] == "#":
            continue
        elif s2[i] != "#" :
            updated_s2 += s2[i-1]
    if s2[-1] != "#":
        updated_s2 += s2[-1]
        
    return ("Yes" if updated_s1 == updated_s2 else "No", updated_s1, updated_s2)
print(both_string_equal("ab##c", "ad#c"))
print(both_string_equal("ab##", "a"))
print(both_string_equal("ab#", "a"))
print(both_string_equal("#ab#", "a"))

# ------------------------------------------------------------------
# ❌ Method 2 :
# First find the location of # in string slice and remove location and prevoius of location
# ! Problem : 
# 1. Multiple # -> find("#") only removes the first #
#    (e.g., "a#b#c" -> "b#c" instead of "c")
# 2. Leading # -> find("#") is 0, so s[:-1] wraps to the end of the string
#    (e.g., "#ab" -> "#aab" instead of "ab")
# 3. No # (when length > 2) -> find("#") is -1, so s[:-2] + s[0:] duplicates prefix
#    (e.g., "abc" -> "aabc" instead of "abc"; length <= 2 like "a" only works by coincidence)
def both_string_equal(s1, s2):
    hash_loc_s1 = s1.find("#")
    hash_loc_s2 = s2.find("#")

    updated_s1 = s1[:hash_loc_s1-1] + s1[hash_loc_s1+1:]
    updated_s2 = s2[:hash_loc_s2-1] + s2[hash_loc_s2+1:]
    
    return ("Yes" if updated_s1 == updated_s2 else "No", updated_s1, updated_s2)
print(both_string_equal("ab#c", "ad#c"))
print(both_string_equal("ab#", "a"))
print(both_string_equal("#ab", "a"))

# -------------------------------------------------------------------
print("CORRECT ---->")
# Correct Method :
# Create a new String and add string if it's not # and pop if it's #
def process(s):
    result = []
    for ch in s:
        if ch == '#':
            if result:                      # Why this? if result is empty to take on that
                result.pop()
        else:
            result.append(ch)
    return ''.join(result)
def both_string_equal(s1,s2):
    updated_s1 = process(s1)
    updated_s2 = process(s2)
    return ("Yes" if updated_s1 == updated_s2 else "No", updated_s1, updated_s2)
print(both_string_equal("ab#c", "ad#c"))   # ('Yes', 'ac', 'ac')
print(both_string_equal("ab##", "a"))      # ('No', '', 'a')
print(both_string_equal("ab#", "a"))       # ('Yes', 'a', 'a')
print(both_string_equal("#ab#", "a"))      # ('Yes', 'a', 'a')
print(both_string_equal("", "#"))          # ('Yes', '', '')
print(both_string_equal("abc###", ""))     # ('Yes', '', '')


print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Not too hard but good concept of iterating on combined array)
# Problem: Given two sentences, find the words that appear exactly once in one sentence and do not appear 
# in the other sentence. Return the words in the order in which they first appear across the two sentences.
#
# Input:
# sentence1 = "apple banana mango"
# sentence2 = "banana orange apple"
# 
# Output: ['mango', 'orange']
# --------------------------------------------------------------------------------------------
# ❌ Method : Wrong
# ! Problem : i have successfully implied don't appear in other sentence but not appear once
def word_check(sen1,sen2):
    result = []
    sen1_arr = sen1.split()
    sen2_arr = sen2.split()
    for word in sen1_arr:
        if word not in sen2_arr:
            result.append(word)
    for word in sen2_arr:
        if word not in sen1_arr:
            result.append(word)
    return result
print(word_check("apple banana mango", "banana orange apple"))
print(word_check("apple apple banana", "banana orange"))

# ----------------------------------------------------------------
# Correct Method :
def word_check(sen1,sen2):
    result = []
    sen1_arr = sen1.split()
    sen2_arr = sen2.split()

    frequency = {}
    for word in sen1_arr + sen2_arr:                        # By Iterating combine array; it takes two condition 
        frequency[word] = frequency.get(word,0) + 1         # 1. Should not repeat in One sentence
                                                            # 2. Should not present in another sentence
    for word in sen1_arr + sen2_arr:
        if frequency[word] == 1:
            result.append(word)
    return result
print(word_check("apple banana mango", "banana orange apple"))
print(word_check("apple apple banana", "banana orange"))

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (I can do it...but good concept used in while not word.startswith)
# Problem: Given a list of strings, find the longest suffix shared by all strings.
# If no common suffix exists, return an empty string.
# Write the Shortest Code
#
# Input:
# ["running", "jogging", "walking"]
#
# Output:
# --------------------------------------------------------------------------------------------
# I will convert this suffix problem to prefix problem
def longest_suffix(arr):
    updated_arr = [word[::-1] for word in arr]
    prefix = updated_arr[0]
    for word in updated_arr[1:]:
        while not word.startswith(prefix):              # Play this loop untill word starts with that prefix
            prefix = prefix[:-1]                        # If it doesn't start with that prefix..remove one word slowly from back
    return prefix[::-1]
print(longest_suffix(["running", "jogging", "walking"]))
    
print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Did on own, but good use of Zip concept)
# Problem: Given two strings of equal length, check whether every character
# in the first string consistently maps to exactly one character in the second string, and vice versa.
#
# Input:
# s1 = "paper"
# s2 = "title"
#
# Output: True
# --------------------------------------------------------------------------------------------
def one_map_check(s1,s2):
    if len(s1) != len(s2):
        return False
    front_dic = {}              # Dictionary mapped from s1 --> s2
    for i in range(len(s1)):
        if s1[i] not in front_dic:
            front_dic[s1[i]] = s2[i]
        elif s1[i] in front_dic:
            if s2[i] != front_dic[s1[i]]:
                return False 
    back_dic = {}
    for i in range(len(s2)):
        if s2[i] not in back_dic:
            back_dic[s2[i]] = s1[i]
        elif s2[i] in back_dic:
            if s1[i] != back_dic[s2[i]]:
                return False 
    return True
print(one_map_check("paper",'tiale'))
print(one_map_check("paper",'title'))

# --------------------------------------------------------
# Method 2 : Cleaner (Using zip concept)
def one_map_check(s1,s2):
    front_dic = {}
    back_dic = {}

    if len(s1) != len(s2):
        return False

    for a,b in zip(s1,s2):                                      # * We can use zip as both are going in same index
        if a in front_dic and front_dic[a] != b:                # to both loops
            return False
            break

        if b in back_dic and back_dic[b] != a:
            return False
            break
        
        front_dic[a] = b
        back_dic[b] = a
    return True

print(one_map_check("paper",'tiale'))
print(one_map_check("paper",'title'))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem statement: Given an array that is a permutation of numbers from 0 to N-1,
# divide it into the maximum number of chunks such that sorting each chunk individually
# and combining them produces the fully sorted array.
#
# Input:
# arr = [1, 0, 2, 3, 4]
#
# --------------------------------------------------------------------------------------------
# ❌ Wrong Thinking:
# I have to only find out the points where it's turning

# arr = [1, 0, 2, 3, 4]
# Output: 4 ([1,0] -- need to sort; [2],[3],[4] they are already sorted so max_chunk so break further)
# arr = [2, 0, 1, 3, 4]
# Output: 3

# ❌ Wrong Thinking:
# What if we do --> if next one is one smaller then add in chunk if not then add in chunk arr
# [1, 0, 2, 3, 4] ==> Here that thinking works
# [2, 0, 1, 3, 4] ==> Here it fails

# ✅ Correct Thinking :
# 0 to N-1 numbers --> It means we are dealing with indices itself 0,1,2,3,4,..
# Current Array window when max value came to its' index we have to make a chunk
def max_chunks(arr):
    max_value = 0
    chunks = 0

    for i in range(len(arr)):
        max_value = max(max_value, arr[i])

        if max_value == i:                  # For an ongoing array when max value came to it's index we should chunk
            chunks += 1
    return chunks
print(max_chunks([1, 0, 2, 3, 4]))

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Interval Type Question + Key sorting Approach)
# Problem statement: Given a list of intervals representing activities,
# select the maximum number of activities that can be performed without overlapping.
#
# Assume an activity ending at time 3 can be followed by another activity starting at time 3.
#
# Input:
# intervals = [[1,3], [2,4], [3,5], [5,7]]
#
# Output: 3 -- [1,3],[3,5],[5,7]
# --------------------------------------------------------------------------------------------
# Thinking loop over intervals and preserve the last and check if for next it >= preserved interval
def max_activity(intervals):
    intervals.sort(key=lambda x:x[1])       # Sort the intervals based on finishing time

    last_end = float('-inf')                # Ending of previous Activity
    count = 0
    selected = []                           

    for start,end in intervals:
        if start >= last_end:               # IF the starting time of new >= last intervals finish
            selected.append([start,end])    # add else skip
            last_end = end
            count += 1
        else:
            continue

    return (count, selected)
# ! Problem : Not considering the Sort by End time
# * Solution : To maximize the number of activities, you must always pick the valid activity that finishes earliest, 
# * leaving the most time available for subsequent activities.

print(max_activity([[1,3], [2,4], [3,5], [5,7]]))
print(max_activity([[1, 10], [2, 3], [4, 5]]))

print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Thinking came in mind, but Coding Can't apply)
# Problem statement: Given a string,
# divide it into as many parts as possible such that each character appears in at most one part.
# Return the lengths of these parts.
#
# Input:
# s = "ababcbacadefegdehijhklij"
#
# Output: "ababcbaca" "defegde" "hijhklij"
# --------------------------------------------------------------------------------------------
# For first ch -- wherever it's last occurance have to split there
#   In this range if any other ch is present outside we have to include that range also in current range

def max_string(s):
    last_position = {}
    for i,ch in enumerate(s):           # Iterating through string and getting last position of each character
        last_position[ch] = i
    
    answer = []

    start = 0                           # Starting and ending of the New String
    end  = 0

    for i,ch in enumerate(s):
        end = max(end, last_position[ch])       # whichever is far will be taken in count

        if i == end:
            answer.append(end-start+1)          # When iteration comes to end ... add lenght of string to ans
            start = i + 1                       # Redefine start from next index (New String)
    return answer
print(max_string("ababcbacadefegdehijhklij"))

print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# Problem statement: You are given two strings, order and s.
#
# The characters in order define the required relative order of characters in s.
# Rearrange s so that characters appearing earlier in order also appear earlier in the result.
#
# Characters not present in order can appear anywhere after the ordered characters.
#
#
# Input:
# order = "cba"
# s = "abcd"
#
# Output: cbad
# --------------------------------------------------------------------------------------------
# Method :
# Assuming : Neither s nor order contains repeated characters.
def order_arrange(order,s):
    updated_s = ""
    for ch in order:
        if ch in s:
            updated_s += ch
        else:
            continue
    for ch in s:
        if ch not in updated_s:
            updated_s += ch
    return updated_s
print(order_arrange('cba','abcd'))

# ---------------------------------------------------------------------
# Method : 
# Considering the Repeating fact also
def order_arrange(order,s):
    frequency = {}
    for ch in s:
        frequency[ch] = frequency.get(ch,0) + 1
    result = ""

    for ch in order:
        result += ch * frequency.get(ch,0)                  # If frequency has multiple use else no present 0
        frequency[ch] = 0                                   # make it zero as already used

    for ch,count in frequency.items():                      # How it taking the additionals?
        result += ch*count                                  # As included one made to 0 and rest will be kept their value
    
    return result
print(order_arrange('cba','abcd'))

print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Very Complex Method Actually)
# Problem statement: Given two strings, determine whether they are exactly one edit apart.
#
# An edit can be:
# 1. Inserting one character.
# 2. Deleting one character.
# 3. Replacing one character.
#
# Input:
# s = "ab"
# t = "acb"
#
# Output:
# --------------------------------------------------------------------------------------------
# Main Thinking: Walk both strings with two pointers; on a mismatch, 
# advance both (replace) or only the longer string's pointer (insert/delete), and verify total edits == 1.

def edit_check(s, t):
    if abs(len(s) - len(t)) > 1:                # Length gap > 1 always requires at least 2 edits, so fail early
        return False

    if len(s) > len(t):                         # Always make `s` the shorter (or equal) string 
        s, t = t, s                             # to avoid duplicate cases

    i = 0                               # Pointer for shorter string `s`
    j = 0                               # Pointer for longer string `t`
    edits = 0                           # Number of edits used so far

    while i < len(s) and j < len(t):            # Compare characters from left to right
        if s[i] == t[j]:
            i += 1                              # Characters match: move both pointers forward
            j += 1
        else:
            edits += 1                          # Mismatch found: spend one edit

            if edits > 1:                       # Stop early once edits exceed 1 
                break

            # Equal length -> Replacement: skip mismatched character in BOTH strings
            # Unequal length -> Insert/Delete: hold `i`, skip extra character in longer `t`
            if len(s) == len(t):
                i += 1
            j += 1

    # Catch a single leftover character at the end of `t` (e.g., "ab" vs "abc")
    if j < len(t) or i < len(s):
        edits += 1

    # Return True only for exactly 1 edit (0 edits means identical strings -> False)
    return edits == 1
print(edit_check("ab","acb"))

print("----------------------10-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem statement: Given an integer array and a number K,
# count the number of contiguous subarrays that contain exactly K odd numbers.
#
# Input:
# arr = [1, 1, 2, 1, 1]
# K = 3
#
# Output:
# --------------------------------------------------------------------------------------------
# Method :
# ? Thinking : Use Varible Sliding Window 
# ? It will Fail => B/c in single window there can have multiple possible Contiguous Arrays...

# -----------------------------------------------------------
# * Method 1 : 
# Core Idea: Counting "exactly k" directly misses leading evens.
# Instead, count subarrays with "at most k" odds, then subtract "at most k - 1".
# Formula: exactly(k) = at_most(k) - at_most(k - 1)

def at_most_k(arr, k):
    if k < 0:                               # Guard for k = 0 (avoids k - 1 = -1 IndexError)
        return 0

    left = 0
    odd_count = 0
    answer = 0

    for right in range(len(arr)):           # Expand window one element at a time
        if arr[right] % 2 != 0:             # Count odd number entering from right
            odd_count += 1

        while odd_count > k:                # Too many odds -> shrink window from left
            if arr[left] % 2 != 0:          # Drop odd count if leaving element is odd
                odd_count -= 1
            left += 1

        answer += right - left + 1          # ? Why (right - left + 1)?
                                            # Every start from left to right is a valid
                                            # subarray ending at right (shrinking left can't add odds)
    return answer


def result(arr, k):
    at_most = at_most_k(arr, k)             # Subarrays with 0, 1, ..., k odds
    less_than_k = at_most_k(arr, k - 1)     # Subarrays with 0, 1, ..., k-1 odds
    return at_most - less_than_k            # Cancels out 0..k-1 -> leaves ONLY exactly k odds

print(result([1, 1, 2, 1, 1],3))
print(result([2, 2, 1, 2, 1, 2],2))

# -----------------------------------------------------------
# Method 2 : 
# Loop inside loop and get all the possible Windows and check if it have k number of odd nums
def result(arr,k):
    count = 0
    for i in range(len(arr)):
        odd = 0
        for j in range(i,len(arr)):             # For each and every number we are taking all possible
            if arr[j] % 2 != 0:                 # windows with k num of odd nums
                odd += 1

            if odd == k:                        # If the window contain k num add in count
                count += 1                      # ? Why we are not breaking here?
                                                # Even numbers we can add in window...this will not affect odd count
                
            elif odd > k:                       # Elif break the window continuos ...
                break
    return count
print(result([1, 1, 2, 1, 1],3))
print(result([2, 2, 1, 2, 1, 2],2))

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem statement: Given an array of positive integers and a positive integer K,
# count the number of contiguous subarrays whose product is strictly less than K.
#
# Input:
# arr = [10, 5, 2, 6]
# K = 100
#
# Output:
# 8
# --------------------------------------------------------------------------------------------
# Individual subarray are also valid
# Will use Varibale Slliding window -- slowly go to right and multiply in current_multiply
# if current_multiply > k -- decrease from left

def subarr_find(arr,k):
    if k <= 1:                                  # All elements >= 1, so product can never be < 1
        return 0                                

    current_multiply = 1
    subarray_count = 0
    left = 0

    for right in range(len(arr)):
        current_multiply *= arr[right]
        while current_multiply >= k:                    # Why >= k ? Invalid Region (Opposite of Strictly less than K)
            current_multiply //= arr[left]              # Shrink from left
            left += 1
        
        subarray_count += right - left + 1              # ? Why (right - left + 1)?
                                                        # Counts individual + middle + full subarrays ending at `right`
                                                        # Also gives 0 automatically if arr[right] >= k (left = right + 1)
    print(subarray_count)
print(subarr_find([10, 5, 2, 6], 100))

print("----------------------12-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Learnt New concept of sorted(), dict(sorted()), sorted of tuple)
# Problem: Given an array, find the element having the second-highest frequency.
# If two elements have the same frequency, return the smaller element.
#
# Input: [4, 4, 2, 2, 2, 7, 7, 5]
# --------------------------------------------------------------------------------------------
def second_high_freq(arr):
    freq = {}
    for num in arr:
        freq[num] = freq.get(num,0) + 1
    # sorted_freq = dict(sorted(freq.items(), key=lambda x:x[1], reverse=True))       # freq.items() ==> [(a,3),(b,2),...]
    sorted_freq = sorted(freq.items(), key=lambda x:(-x[1],x[0]))
    max_freq = sorted_freq[0][1]                # Obviously first one will be max...now lower than this max will be ans

    for num,count in sorted_freq:
        if count < max_freq:
            return num
    return None
print(second_high_freq([4, 4, 2, 2, 2, 7, 7, 5]))  # 4
print(second_high_freq([1, 1, 2, 2, 3]))           # 3
print(second_high_freq([1, 1, 2, 2]))              # None
print(second_high_freq([5, 5, 5]))                 # None

print("----------------------13-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array, print all elements that appear exactly two times.
#
# Input: [1, 2, 3, 2, 4, 5, 1, 6]
# OUtput: [1,2]
# --------------------------------------------------------------------------------------------
from collections import Counter
arr = [1, 2, 3, 2, 4, 5, 1, 6]

freq = Counter(arr)
result = []
for num,count in freq.items():
    if count == 2:
        result.append(num)
print(freq)
print(result)

print("----------------------14-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array and an integer K,
# select K elements such that the difference between the largest and smallest selected elements is minimum.
#
# Input: [7, 3, 2, 4, 9, 12, 56]
# K = 3
#
# Output:
# --------------------------------------------------------------------------------------------
# Use window
# ❌ Wrong ! Here I am using Contiguous subarray but according to question it can be from anywhere..
def selection(arr,k):
    window = arr[:k]
    max_ele = max(window)
    min_ele = min(window)
    diff = max_ele - min_ele
    
    for right in range(k,len(arr)):
        window.append(arr[right])
        window.pop(0)
        max_ele = max(window)
        min_ele = min(window)
        diff = min(diff, max_ele - min_ele)
    return diff

print(selection([7, 3, 2, 4, 9, 12, 56], 3), "Wrong")  # 2
print(selection([10, 1, 100, 2, 50, 3], 3), "Wrong")   # 2
# ------------------------------------------------------------
# ✅ Method 2 : Sort and use Window
def selection(arr,k):
    arr.sort()
    minimum = float('inf')

    for i in range(len(arr) -k +1):
        difference = arr[i+k-1] - arr[i]
        minimum = min(minimum, difference)
    return minimum
print(selection([7, 3, 2, 4, 9, 12, 56], 3))  # 2
print(selection([10, 1, 100, 2, 50, 3], 3))   # 2

print("----------------------15-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI(Learnt about the forgiveness of Slicing)
# Problem: Rearrange the array so that positive and negative numbers appear alternately,
# starting with a positive number.
# Preserve the original relative order of positive and negative numbers.
# If one group has extra elements, place them at the end.
#
# Input: [1, 2, -3, -4, 5, -6, 7]
#
# Output:
# --------------------------------------------------------------------------------------------
def relative_order(arr):
    pos_num = [i for i in arr if i>=0]
    neg_num = [i for i in arr if i<0]
    result = []
    
    for i,j in zip(pos_num,neg_num):                # ** ZIP is also very forgivefull...if one is great length
        result.extend([i,j])                        # It will iterate only upto smaller possible
    
    k = min(len(pos_num), len(neg_num))             # * Note : I was doubtful as Slice will give error 
    result.extend(pos_num[k:])                      # * If the index is not present
    result.extend(neg_num[k:])                      # ** Slicing is Python in very Forgivefull...and give [] if no present

    return result
print(relative_order([1, 2, -3, -4, 5, -6, 7]))


print("----------------------16-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Find the length of the longest sequence of consecutive integers present in the array.
# The numbers do not need to be adjacent in the original array.
#
# Input: [100, 4, 200, 1, 3, 2]
# Output: 4 (1,2,3,4)
# --------------------------------------------------------------------------------------------
# Method 1 :
def consecutive_integer(arr):
    if not arr:
        return 0
    nums = sorted(set(arr))                 # Set is taken to counter the Duplicates
    count = 1
    max_count = 1
    for i in range(1,len(nums)):
        if nums[i] == nums[i-1] + 1:
            count += 1
        else:
            count = 1
        max_count = max(max_count, count)
    return max_count
print(consecutive_integer([100, 4, 200, 1, 3, 2]))  # 4
print(consecutive_integer([1, 2, 3, 4]))            # 4
print(consecutive_integer([1, 2, 2, 3]))            # 3
print(consecutive_integer([5]))                     # 1
print(consecutive_integer([]))                      # 0

# --------------------------------------------------------------
# Method 2 :
def consecutive_integer(arr):
    nums = set(arr)
    max_count = 0
    for num in nums:
        if num-1 not in nums:
            current = num
            length = 1
            while current+1 in nums:
                current += 1
                length += 1
            max_count = max(max_count, length)
    return max_count
print(consecutive_integer([100, 4, 200, 1, 3, 2]))  # 4
print(consecutive_integer([1, 2, 3, 4]))            # 4
print(consecutive_integer([1, 2, 2, 3]))            # 3
print(consecutive_integer([5]))                     # 1
print(consecutive_integer([]))                      # 0

# METHOD 1: Using Sorting + Set
# Logic: Remove duplicates, sort the numbers, then count
# consecutive elements by comparing adjacent values.
# Time: O(n log n) | Space: O(n)

# METHOD 2: Using Set + Sequence Start
# Logic: Start counting only when num-1 is not present in the set.
# Continue counting while the next consecutive number exists.
# Time: O(n) average | Space: O(n)

print("----------------------17-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Find the element whose value is closest to the average of all array elements.
# If there is a tie, return the smaller element.
#
# Input: [2, 4, 6, 8]
#
# Output: average = 5 ; closest is 4,6 -- 4(ans)
# --------------------------------------------------------------------------------------------
def closest_avg(arr):
    if not arr:
        return None
    avg = sum(arr)/len(arr)
    prev_smallest_ele = float('inf')
    prev_diff = float('inf')
    for ele in arr:
        current_diff = abs(ele-avg)
        if prev_diff > current_diff:
            prev_diff = current_diff
            prev_smallest_ele = ele
        elif prev_diff == current_diff:
            prev_smallest_ele = min(prev_smallest_ele, ele)
    return prev_smallest_ele

    
print(closest_avg([2, 4, 6, 8]))

print("----------------------18-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI 
# ? LIttle Doubt and Confusing though
# Problem: You are given an array where each element represents the
# maximum number of steps you can jump forward from that position.
# Find the minimum number of jumps needed to reach the last index.
# Assume the last index is reachable.
#
# Input: [2, 3, 1, 1, 4]
# Output: 2
# --------------------------------------------------------------------------------------------
def min_jum(arr):
    jumps = 0
    current_end = 0         # The farthest index reachable using the current number of jumps
    farthest = 0            # The farthest index we can reach from anywhere within the current jump window

    for i in range(len(arr)-1):                 # We will not iterate to last index
        farthest = max(farthest, i + arr[i])    # How farthest i can go


        # We only "commit" to a jump when we've scanned the entire current reachable window.
        # This is greedy: we always extend the window to the farthest point seen so far.
        if i == current_end:
            jumps += 1
            current_end = farthest
    return jumps

print(min_jum([2, 3, 1, 1, 4]))
# Main Idea :
# Greedily scan each index, tracking the farthest reachable position within the current jump's coverage, 
# and only increment the jump count when that coverage is exhausted 
# — extending the coverage to the farthest point seen.
        