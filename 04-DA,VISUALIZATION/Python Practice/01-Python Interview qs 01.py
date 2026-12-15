print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# ** VVI (BitWise XOR New Concept)
# You are given an encoded array and the first original value.
# The encoded array is created using:
# encoded[i] = original[i] ^ original[i + 1]

# Recover the original array.
# Input:
# encoded = [1, 2, 3] ; first = 1
#
# Output:
# --------------------------------------------------------------------------------------------

# ==================================================
# BITWISE XOR: DECODE XORED ARRAY
# ==================================================
# 1. PROBLEM STATEMENT & XOR THEORY
# An encoded array is created using:
#   encoded[i] = original[i] ^ original[i + 1]
#
# Here, `^` (math symbol: ⊕) represents the bitwise XOR (Exclusive OR) operator.
# Given `encoded` and the first element `first` of `original`, recover the
# full `original` array.
#
# Bitwise XOR Truth Table:
#   1 ^ 1 = 0   (Same bits -> 0)
#   0 ^ 0 = 0   (Same bits -> 0)
#   0 ^ 1 = 1   (Different bits -> 1)
#   1 ^ 0 = 1   (Different bits -> 1)
#
# Key Property (Reversible):
#   If `c = a ^ b`, then `a = c ^ b` and `b = c ^ a`.


# --------------------------------------------------
# 2. FORMULA DERIVATION & DRY RUN
# Since:      encoded[i] = original[i] ^ original[i + 1]
# Applying reversibility gives:
#             original[i + 1] = encoded[i] ^ original[i]
#
# Dry Run (encoded = [1, 2, 3], first = 1):
#   original[0] = 1
#   original[1] = 1 ^ 1 = 0
#   original[2] = 2 ^ 0 = 2
#   original[3] = 3 ^ 2 = 1
#   Final Output: [1, 0, 2, 1]


# --------------------------------------------------
# 3. PYTHON IMPLEMENTATION

# Quest : Recover the original array given `encoded` and `first`?
def decode(encode, first):
    original = [first]         # Start original list with the known 1st element

    for num in encode:
        next_original = original[-1] ^ num
                               # original[-1] accesses the latest decoded value;
                               # XORing it with `num` gives the next element

        original.append(next_original)
                               # Append newly decoded element to original list

    return original

encoded = [1, 2, 3]
first = 1
print(decode(encoded, first))  # Output: [1, 0, 2, 1]



print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string containing letters and special characters,
# reverse only the letters. Keep special characters at their original positions.
#
# Input: "a-bC-dEf"
# Output:
# --------------------------------------------------------------------------------------------
# First extract all the letters then reverse it then match and change in each position
# I know this method is complicated but lets try..
def change_position(string):
    new_arr = list(string)
    positions = []
    letters = []

    for i,s in enumerate(new_arr):
        if "a"<= s <= "z" or "A" <= s <= "Z":
            positions.append(i)
            letters.append(s)

    letters.reverse()           # Reverse the letters in position
    for position,letter in zip(positions,letters):
        new_arr[position] = letter
    return "".join(new_arr)
print(change_position("a-bC-dEf"))

# * Method 2 :
# Use two pointers and start from both left and right whenver there is any alphabet just swap
def reverse_only_letters(s):
    chars = list(s)

    left = 0
    right = len(chars)-1

    while left < right:
        if not chars[left].isalpha():
            left += 1
        elif not chars[right].isalpha():
            right -= 1
        else:
            chars[left],chars[right] = chars[right],chars[left]
            left += 1
            right -= 1
    return "".join(chars)
print(reverse_only_letters("a-bC-dEf"))

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Did Method 1 manually but Method 2 is very good)
# * Sliding window but without tracking in reeal window
# Problem: Given a string, find the length of the longest substring that contains no repeated characters.
#
# Input:  "abcabcbb"
# Output: 3
# --------------------------------------------------------------------------------------------
# Method 1 :
# Sliding Window Approach and check in each sliding if all are present in set
def longest_substring(s):
    seen = set()

    window = ""
    max_len = 0
    for ch in s:
        window += ch
        while len(window) != len(set(window)):
            window = window[1:]
        
        max_len = max(max_len, len(window))
    return max_len
print(longest_substring("abcabcbb"))

# -----------------------------------------------------------------
# * Method 2 :
# Tracing Indices with two pointers rather than real string
# We will not be tracking window in real; we will only track that window's (left:right)
# max_len = right-left+1
def longest_substring(s):
    left = 0                    # Left Indices of Current Window; 
    max_len = 0
    last_seen = {}              # To track is there any duplicate or not
    
    for right,ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1                # if found make the window from next onwards
        last_seen[ch] = right
        max_len = max(max_len, right-left+1)
    return max_len
print(longest_substring("abcabcbb"))

# METHOD 1: Sliding Window Using String and Set
# Logic: Expand the window by adding characters. If duplicates
# exist, remove characters from the beginning until all are unique.
# Time: O(n²) | Space: O(n)

# METHOD 2: Sliding Window Using Last-Seen Indices
# Logic: Store each character's latest index in a dictionary.
# If a duplicate appears inside the current window, move left
# to the index immediately after its previous occurrence.
# Time: O(n) | Space: O(min(n, k))

print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array of positive integers and a target sum,
# find the minimum length of a contiguous subarray
# whose sum is greater than or equal to the target.
#
# Return 0 if no such subarray exists.
#
# Input:
# target = 7
# nums = [2, 3, 1, 2, 4, 3]
#
# Output:
# --------------------------------------------------------------------------------------------
# Here we need to track of current window sum also..
def target_sum_subarray(nums,target):
    left = 0
    min_len = float('inf')
    current_sum = 0

    for right,num in enumerate(nums):
        current_sum += num
        while current_sum >= target:
            min_len = min(min_len, right-left+1)
            current_sum -= nums[left]
            left += 1
    return min_len if min_len != float('inf') else 0
print(target_sum_subarray([2, 3, 1, 2, 4, 3], 7))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# * In method 2 good function of storing left and right index rather than slicing the string everytime..
# Problem: Given two strings s and t,
# find the smallest substring of s that contains all characters of t,
# including their frequencies.
# If no such substring exists, return an empty string.
#
# Input:
# s = "ADOBECODEBANC"
# t = "ABC"
#
# Output:
# --------------------------------------------------------------------------------------------
# * In sliding window problems:
# * Check/update answer BEFORE shrinking the window.

# Method 1 :
# Sliding Window and check if current window's freq dictionary is super set of t's freq dictionary.
# I am creating a function which tracks if all value in freq is present in freq_text
def is_valid(main_dictionary, sub_dictionary):
    for ch in sub_dictionary:
        if main_dictionary.get(ch, 0) < sub_dictionary[ch]:
            return False
    return True

def smallest_substring(s,t):
    freq = {}
    for ch in t:
        freq[ch] = freq.get(ch,0) + 1
    # print(freq)

    left = 0
    min_len = float('inf')
    min_str = ""
    freq_text = {}

    for right,ch in enumerate(s):
        freq_text[ch] = freq_text.get(ch,0) + 1
        while is_valid(freq_text, freq):
            curr_len = right-left+1                     # * For minimum first check then do the changes in window
            if curr_len < min_len:
                min_len = curr_len
                min_str = s[left:right+1]

            if freq_text[s[left]] > 1:
                freq_text[s[left]] -= 1
            else:
                del freq_text[s[left]]
            left += 1
    return min_len, min_str

print(smallest_substring("ADOBECODEBANC", "ABC"))  # Output: "BANC"
print(smallest_substring("ABC_A_B_C", "ABC"))      # Output: "ABC"

# --------------------------------------------------------------
# * Method 2 :
# Rather than of check if freq is subset or not...we will check length of freq
def smallest_substring(s,t):
    freq_t = {}
    for ch in t:
        freq_t[ch] = freq_t.get(ch,0) + 1
    required_len = len(freq_t)              # Length of unique characters in target string


    left = 0
    freq_current_window = {}
    formed = 0                              # Number of characters matching with target

    best = (float("inf"), 0, 0)             # * Track (window_length, left_idx, right_idx) to avoid slicing inside the loop

    for right,ch in enumerate(s):
        freq_current_window[ch] = freq_current_window.get(ch,0) + 1         # increasing current window freq
        if ch in freq_t and freq_current_window[ch] == freq_t[ch]:
            formed += 1                         # increasing formed if they match exact number
        
        while left <= right and formed==required_len:
            current_len = right-left+1
            if current_len < best[0]:
                best = (current_len,left,right)
            
            left_ch = s[left]               # Character which will leave the current window
            freq_current_window[left_ch] -= 1
            if left_ch in freq_t and freq_current_window[left_ch] < freq_t[left_ch]:
                formed -= 1
            left += 1
    return "" if best[0] == float('inf') else s[best[1]:(best[2]+1)]
print(smallest_substring("ADOBECODEBANC", "ABC"))  # Output: "BANC"
print(smallest_substring("ABC_A_B_C", "ABC"))      # Output: "ABC"


# METHOD 1: Sliding Window with Frequency Dictionary Validation
# Logic: Build frequency dictionaries for t and the current window.
# Use is_valid() to check whether the current window contains
# all required characters with their required frequencies.
# Shrink the window while it remains valid and update the minimum.
# Time: O(n * k) | Space: O(n + k)

# METHOD 2: Sliding Window Using Formed Counter
# Logic: Track how many unique target characters have reached
# their required frequencies using the formed counter.
# When formed == required_len, the window is valid.
# Shrink the window while valid and update the minimum length.
# Time: O(n + k) | Space: O(n + k)

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Very Good Approach)
# Problem: Given a string,
# find the longest substring that reads the same forward and backward. (Palindrome)
#
# Input:  "babad"
# Output: 'bab'
# --------------------------------------------------------------------------------------------
# Sliding Window and in each window we have to check if == from start and end
# But this will be so much Complicated
def longest_palindrome(s):
    best = [0,0,0]             # (max_len, left,right) --> to avoid slicing everytime
    for i in range(len(s)):
        # Odd Length Palindrome
        # we are going to left and right untill both side character matches
        left = i
        right = i
        while (left >= 0 and right < len(s) and s[left]==s[right]):
            curr_len = right-left+1
            if curr_len > best[0]:
                best = [curr_len, left,right]
            left -= 1
            right += 1
        # Even Length Palindrome
        # if i, i+1 are both equal then it will be qualified for Even length palindrome
        left = i
        right = i+1
        while (left >= 0 and right < len(s) and s[left]==s[right]):
            curr_len = right-left+1
            if curr_len > best[0]:
                best = [curr_len, left,right]
            left -= 1
            right += 1
    return s[best[1]:best[2]+1]
print(longest_palindrome('babad'))
        
print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given a string containing uppercase English letters and an integer k,
# you can replace at most k characters with any other uppercase English character.
# Find the length of the longest substring containing the same character after performing at most k replacements.
#
# Input:
# s = "AABABBA"
# k = 1
#
# Output: 4
# --------------------------------------------------------------------------------------------
# I have to check individual longest substring with how much other letters
# Sliding Window --> check in each window any character which have max_freq --> replacement will be
# window_length - max_freq; if it's >k window not valid squeeze else check max_length
def character_replacement(s,k):
    frequency = {}
    left = 0
    max_frequency = 0                   # in current Window character which have maximum freq.
    max_len = 0

    for right in range(len(s)):
        ch = s[right]
        frequency[ch] = frequency.get(ch,0) + 1
        max_frequency = max(max_frequency, frequency[ch])
        window_len = right-left+1
        replacements = window_len - max_frequency               # How much replacements will make it all same char
        if replacements > k:
            frequency[s[left]] -= 1
            left += 1
        max_len = max(max_len, window_len)

print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (3rd step..i first tried it but end up not giving elif conditions..)
# Problem: Given an integer array, find the third-largest distinct element.
# If fewer than three distinct elements exist, return the largest element.
#
# Input:  [10, 5, 20, 8, 20, 15]
# Output:
# --------------------------------------------------------------------------------------------
# Method 1 : Obviously Sorting and get...
# As it said to be distinct --> create set then sort it
def third_largest_element(nums):
    set_num = sorted(set(nums))
    return set_num[2]
print(third_largest_element([10, 5, 20, 8, 20, 15]))

# ---------------------------------------------------------
# Method 2 : Without Sorting
def third_largest_element(nums):
    largest = float('-inf')
    for num in nums:
        if num > largest:
            largest = num

    sec_largest = float('-inf')
    for num in nums:
        if num > sec_largest and num < largest:
            sec_largest = num

    thr_largest = float('-inf')
    for num in nums:
        if num > thr_largest and num < sec_largest:
            thr_largest = num
    
    if thr_largest == float('-inf'):                # If fewer than 3 distinct return the largest
        return largest

    return largest,sec_largest,thr_largest
print(third_largest_element([10, 5, 20, 8, 20, 15]))

# -------------------------------------------------------------
# Method 3 : We can make it in one loop
def third_largest_element(nums):
    first = second = third = float('-inf')

    for num in nums:
        if num == first or num == second or num == third:
            continue
        
        if num > first:
            third = second
            second = first
            first = num
            # But if we do only this will not workout...we have to give other conditions also
        elif num > second:
            third = second
            second = num
        elif num > third:
            third = num
    if third == float('-inf'):
        return first
    return (first,second,third)
print(third_largest_element([10, 5, 20, 8, 20, 15]))

print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array,
# find an index where the sum of all elements to its left is equal to the sum of all elements to its right.
# Return the leftmost such index. Return -1 if no such index exists.
#
# Input:  [1, 7, 3, 6, 5, 6]
# Output: 3
# --------------------------------------------------------------------------------------------
# First think i have in mind was slicing...but we should think separetly slicing in every loop is too complex
def find_index(nums):
    left_sum = 0
    right_sum = sum(nums)-nums[0]
    if left_sum == right_sum:               # Edge cases for if sum came at index 0 only
        return 0

    for i in range(1,len(nums)):
        left_sum += nums[i-1]
        right_sum -= nums[i]
        if left_sum == right_sum:
            return i
    return -1
print(find_index([1, 7, 3, 6, 5, 6]))  # 3
print(find_index([2, 1, -1]))          # 0

# --------------------------------------------------------------
# Method 2 :
def find_index(nums):
    total_sum = sum(nums)
    left_sum = 0
    for i,num in enumerate(nums):
        if left_sum == total_sum - left_sum - num:
            return i
        left_sum += num
    return -1
print(find_index([1, 7, 3, 6, 5, 6]))  # 3
print(find_index([2, 1, -1]))          # 0

print("----------------------10-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (New concept applied...defaultdict)
# Problem: Given an array of strings, group all anagrams together.
# Anagrams are words containing the same characters in a different order.
#
# Input:
# ["eat", "tea", "tan", "ate", "nat", "bat"]
#
# Output:
# [
#     ["eat", "tea", "ate"],
#     ["tan", "nat"],
#     ["bat"]
# ]
# --------------------------------------------------------------------------------------------
# Method 1 :
# Just sort it and check equality
def group_anagrams(arr):
    result = []
    new_arr = ["".join(sorted(x)) for x in arr]                     # Creting an array where all words are sorted
    word_index = {}                                                 # store all same value words index
    for index,word in enumerate(new_arr):
        if word in word_index:
            word_index[word].append(index)
        else:
            word_index[word] = [index]

    for key,value in word_index.items():
        curr_result = []
        for i in value:
            curr_result.append(arr[i])
        result.append(curr_result)
    return result
print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))

# ----------------------------------------------------------------
# For each same type of Key we are placing all the values combination in dictionary
# * What's the use of defaultdict here...if key present
from collections import defaultdict
# * Method 2 :
def group_anagrams(words):
    groups = defaultdict(list)                          # Whenever a key does not exist, create it automatically with an empty list [].
    for word in words:
        key = "".join(sorted(word))
        groups[key].append(word)                        # If key exist just append; if not exist create [] then append

    print(groups)                                       
    return list(groups.values())                        # Give array of only values not keys
print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))


# METHOD 1: Sorting + Index Mapping
# Logic: Sort each word to create a common key for anagrams.
# Store the original indices of words having the same sorted key.
# Finally, use those indices to build the grouped result.
# Time: O(n * m log m) | Space: O(n * m)

# METHOD 2: Sorting + defaultdict
# Logic: Sort each word to create a common key.
# Use defaultdict(list) to automatically create an empty list
# for a new key, then append words having the same key.
# Return all dictionary values as the final groups.
# Time: O(n * m log m) | Space: O(n * m)

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Good Approach)
# Problem: Given a string containing only characters a, b, and c,
# count the number of substrings that contain at least one occurrence of all three characters.
#
# Input:  "abcabc"
# Output:
# --------------------------------------------------------------------------------------------
# We will use Sliding window but will not track real word, will track only indices
# Problem : It will have issue...we are finding minimum possible window where all are present but it can be extended too

# Method :
# Store the last occurrence of a, b, c; 
# min(last_seen)+1 counts all valid substrings ending at the current position.
def substring_num(s):
    last_seen = {
        'a' : -1,
        'b' : -1,
        'c' : -1
    }
    count = 0
    for i in range(len(s)):
        last_seen[s[i]] = i
        minimum = min(last_seen.values())
        count += minimum + 1
    return count
print(substring_num("abcabc"))

print("----------------------12-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Understanding question is more important)
# Problem: Each balloon is represented by an interval [start, end] on the X-axis.
# An arrow can burst all balloons that overlap at the point where the arrow is shot.
# Find the minimum number of arrows required to burst all balloons.
#
# Input:
# [[10, 16], [2, 8], [1, 6], [7, 12]]
#
# Output:
# --------------------------------------------------------------------------------------------
# Understanding :
# 1-----6
#   2-------8
#         7-------12
#              10-------16
# Arrow shot in 1---6 that can burst 2---8 but not 7---12
def min_arrows(arr):
    # Sort the array based on end position on x_axis
    final_arr = sorted(arr,key=lambda x:x[1])
    print(final_arr)
    arrow_positions = final_arr[0][1]
    arrows = 1
    for start,end in final_arr[1:]:
        if start > arrow_positions:
            arrows += 1
            arrow_positions = end
    return arrows
print(min_arrows([[10, 16], [2, 8], [1, 6], [7, 12]]))

print("----------------------13-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Very Good Question...Good Implementation)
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
# * Method:
# * GOOD CONCEPT
# Treat every 0 as -1 and every 1 as +1. A subarray has equal 0s and 1s if and only 
# If the same prefix sum appears twice, the elements between those two positions must sum to 0. 
# Since we converted 0 → -1 and 1 → +1, a sum of 0 means equal numbers of 0s and 1s.
def max_subarray(arr):
    first_seen = {0: -1}            # Storing all the first_seen of prefix_sum
                                    # 0 at -1 to count subarrays starting from first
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
# * VVI (Know the Method, but today own Montonic Stack Method)
# Problem: Given an array, find the next greater element for every element.
# The next greater element is the first element to the right that is greater than the current element.
# If no greater element exists, return -1.
#
# Input:  [4, 5, 2, 10, 8]
# Output: [5, 10, 10, -1, -1]
# --------------------------------------------------------------------------------------------
# Method 1 :
def next_greater_element(nums):
    result = []
    for i in range(len(nums)):
        curr_greater = nums[i]
        for j in range(i+1,len(nums)):
            if nums[j] > curr_greater:
                curr_greater = nums[j]
                break
        if curr_greater == nums[i]:
            curr_greater = -1
        result.append(curr_greater)
    return result
print(next_greater_element([4, 5, 2, 10, 8]))

# -----------------------------------------------------
# * Method 2 : Using Monotonic Stack
# Wek are using a monotonic stack; by storing indices of elements that are still waiting for a greater element
def next_greater_element(nums):
    result = [-1] * len(nums)
    stack = []                      # stores indices of elements waiting for a greater element

    for i in range(len(nums)):
        while stack and nums[i] > nums[stack[-1]]:
            index = stack.pop()
            result[index] = nums[i]
        stack.append(i)
    return result

print(next_greater_element([4, 5, 2, 10, 8]))

print("----------------------15-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string containing words separated by spaces, reverse the order of the words.
# Remove extra spaces between words and at the beginning or end.
#
# Input:
# "  Python   is very powerful  "
#
# Output:
# "powerful very is Python"
# --------------------------------------------------------------------------------------------
def reverse_order(sent):
    sent_arr = sent.split()
    sent_arr.reverse()
    return " ".join(sent_arr)

print(reverse_order("  Python   is very powerful  "))

print("----------------------16-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given two strings, ransomNote and magazine,
# determine whether the first string can be constructed using characters from the second string.
# Each character in magazine can only be used once.
#
# Input:
ransomNote = "aa"
magazine = "aab"
#
# Output:
# --------------------------------------------------------------------------------------------
from collections import Counter
def can_construct(ransomNote, magazine):
    available = Counter(magazine)
    for ch in ransomNote:
        if available[ch] == 0:
            return False
        available[ch] -= 1
    return True
print(can_construct(ransomNote, magazine))

print("----------------------17-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Good Methods...)
# * Dictionary Method, learnt new Concept iter, next
# * XOR Concept applied
# Problem: Two strings are given. The second string contains all the characters
# of the first string plus one additional character in a different position.
# Find the additional character.
#
# Input:
# s = "abcd"
# t = "abcde"
#
# Output:
# "e"
# --------------------------------------------------------------------------------------------
# Method 1 :
# ❌ Fails for Repeeating Character
# What if i get the set and take differnce of set
def additional_character(s,t):
    s_chr = set(s)
    t_chr = set(t)
    return t_chr - s_chr
print(additional_character('abcd', 'abcde'))
print(additional_character("a", "aa"))        # "a"❌

# ------------------------------------------------------
# * Method 2 :
from collections import Counter

def additional_character(s, t):
    diff = Counter(t) - Counter(s)
    return next(iter(diff))
print(additional_character('abcd', 'abcde'))
print(additional_character("a", "aa"))        

# *iter(diff) creates an iterator—a lightweight pointer that steps through the keys of diff one at a time.
# *next(...) pulls the very first key from that iterator ('e') and stops immediately.
# *We can get Differnce b/w two dictionary and compare both also

# -----------------------------------------------------------
# * Method 3 : XOR Operator
# XORing a character with itself give 0 x^x = 0 ; XORing with 0 returns the character x^0 = x
# XORing every character in s and t will cancel out all paired elem and keep rest
def find_difference(s,t):
    result = 0
    for ch in s:
        result ^= ord(ch)
    for ch in t: 
        result ^= ord(ch)
    return chr(result)
print(additional_character('abcd', 'abcde'))
print(additional_character("a", "aa"))   

print("----------------------18-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Good Process)
# Problem: Given an array, count pairs of indices (i, j) such that:
# - nums[i] == nums[j]
# - i < j
#
# Input:  [1, 2, 3, 1, 1, 3]
# Output: 4
# --------------------------------------------------------------------------------------------
# Method 1 :
# We can do it obviously with 2 loops

# Method 2 :
# Try with one loop
# We traverse the array once and keep track of the frequency of each number.
# When we encounter a number, it can form a new pair with every previous occurrence of the same number.
def num_identical_pairs(nums):
    frequency = {}
    pairs = 0
    for num in nums:
        if num in frequency:
            pairs += frequency[num]
        frequency[num] = frequency.get(num,0) + 1
    return pairs
print(num_identical_pairs([1, 2, 3, 1, 1, 3]))

print("----------------------19-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Method 1 done by me...Method 2 approach is good)
# Problem: Given an array where each element represents the height of a vertical line,
# find two lines that together with the x-axis form a container holding the maximum water.
#
# Input:  [1, 8, 6, 2, 5, 4, 8, 3, 7]
# Output: 49
# --------------------------------------------------------------------------------------------
# I have to find two maximum height..that's it..
# Area = height x distance b/w them
def max_area(lines):
    max_area = 0
    for left in range(len(lines)):
        left_ele = lines[left]
        for right in range(left+1,len(lines)):
            right_ele = lines[right]
            area = (right-left)*min(left_ele,right_ele)
            max_area = max(max_area, area)
    return max_area
print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))

# ----------------------------------------------------------
# * Method 2 : Two Pointer Approach
# Start with widest possible container...gradually decrease container
# ? Why moving the Shorter pointer works?
# You give up 1 unit of width in exchange for the chance to find a taller wall that increases the bottleneck height.
def max_area(height):
    left = 0
    right = len(height)-1

    maximum = 0

    while left<right:
        width = right-left
        current_height = min(height[left], height[right])
        area = width * current_height
        maximum = max(maximum, area)

        if height[left]<height[right]:
            left += 1
        else:
            right -= 1
    return maximum
print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))

print("----------------------20-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI(Known question but with diff approach)
# Problem: Given an integer array,
# rearrange it so that all even numbers appear before all odd numbers.
# The relative order needs to be maintained.
#
# Input:  [3, 1, 2, 4, 7, 6]
# Output: [6, 4, 2, 1, 7, 3]
# --------------------------------------------------------------------------------------------
# * Two Pointers Partitioning approach
# keep all the event numbers before left pointer
# keep all the odd numbers after right pointer
def sort_by(nums):
    left = 0
    right = len(nums)-1
    while left<right:
        if nums[left]%2 == 0:
            left += 1
        elif nums[right]%2 != 0:
            right -= 1
        else:
            nums[left],nums[right] = nums[right],nums[left]
            left += 1
            right -= 1
    return nums
print(sort_by([3, 1, 2, 4, 7, 6]))

print("----------------------21-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given an integer array, replace every element with
# the greatest element among the elements to its right.
# Replace the last element with -1.
#
# Input:  [17, 18, 5, 4, 6, 1]
# Output: [18, 6, 6, 6, 1, -1]
# --------------------------------------------------------------------------------------------
# ❌ Wrong Method :
# Here we are calculating rightmost greatest element than current..
# But we need rightmost greater elements
def greatest_element_right(arr):
    ans = [-1] * len(arr)
    stack = []
    for i in range(len(arr)):
        while stack and arr[i]>arr[stack[-1]]:
            index = stack.pop()
            ans[index] = arr[i]
        stack.append(i)
    print(ans)
print(greatest_element_right([17, 18, 5, 4, 6, 1]))

# -------------------------------------------------------
# ✅ Method : We will come from right to left
def replace_elements(arr):
    maximum = -1
    for i in range(len(arr)-1,-1,-1):
        current = arr[i]
        arr[i] = maximum                    # Directly mutating original arr
        maximum = max(maximum, current)
    return arr
print(replace_elements([17, 18, 5, 4, 6, 1]))

print("----------------------22-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Method 1 done by me, Method 2 not...but Method 1 implementation by me very nice.)
# Problem: You have a flowerbed represented by an array containing 0 and 1.
# - 0 represents an empty position.
# - 1 represents a position where a flower already exists.
# You cannot plant flowers in adjacent positions.
#
# Determine whether n new flowers can be planted without violating this condition.
#
# Input:
# flowerbed = [1, 0, 0, 0, 1]
# n = 1
#
# Output: True 1000000001
# --------------------------------------------------------------------------------------------
# * Method 1 :
# Can we find for each 2 adjacent 1 how much space is there/ 0 is there
#       if 1 0 --> 0 flower
#       if 2 0 --> 0 flower
#       if 3 0 --> 1 flower
#       if 4 0 --> 1 flower
#       if 5 0 --> 2 flower
#       if 6 0 --> 2 flower
#       if 7 0 --> 3 flower
#       if 8 0 --> 3 flower
# But in this case we have to also check for end cases --> starting or ending with 0
#       if 1 0 --> 0 flower
#       if 2 0 --> 1 flower
#       if 3 0 --> 1 flower
#       if 4 0 --> 2 flower
#       if 5 0 --> 2 flower

def new_flowers_plant(bed,n):
    flower_position = []

    for i in range(len(bed)):
        if bed[i] == 1:
            flower_position.append(i)
    new_placed_count = 0

    # Edge case: no existing flowers in the bed
    if not flower_position:
        return n <= (len(bed) + 1) // 2

    # Middle gaps between adjacent flowers
    for i in range(1,len(flower_position)):
        zero_count = flower_position[i]-flower_position[i-1]-1
        if zero_count > 0:
            new_placed_count += (zero_count - 1)//2                 # ? Just identified from the pattern

    # Left Edge cases
    zero_count_left = flower_position[0]
    zero_count_right = (len(bed) - 1) - flower_position[-1]
    new_placed_count += zero_count_left // 2                        # ? Identified from the pattern
    new_placed_count += zero_count_right // 2

    return n <= new_placed_count
print(new_flowers_plant([1, 0, 0, 0, 1],1))
print(new_flowers_plant([1, 0, 0, 0, 1],2))
print(new_flowers_plant([1, 0, 1, 0, 1],1))
print(new_flowers_plant([0, 0, 1],1))
print(new_flowers_plant([0, 0, 0],1))
print(new_flowers_plant([0, 0, 0],2))
print("---")
# ------------------------------------------------------------
# * Method 2 :
# In every step keep checking if left and right element is also 0 or not...
# if so change it to 1 immediately; why? if we not change next step will count again..
def can_place_flowers(flowerbed,n):
    count = 0
    for i in range(len(flowerbed)):
        if flowerbed[i] == 0:
            left_empty = (i == 0 or flowerbed[i-1]==0)                      # left and right position
                                                                            # also 0 or not
            right_empty = (i==len(flowerbed)-1 or flowerbed[i+1]==0)
            
            if left_empty and right_empty:
                flowerbed[i] = 1
                count += 1
            if count >= n:
                return True
    return count >= n
print(can_place_flowers([1, 0, 0, 0, 1],1))
print(can_place_flowers([1, 0, 0, 0, 1],2))
print(can_place_flowers([1, 0, 1, 0, 1],1))
print(can_place_flowers([0, 0, 1],1))
print(can_place_flowers([0, 0, 0],1))
print(can_place_flowers([0, 0, 0],2))


# METHOD 1: Counting Available Positions Between Flowers
# Logic: Store the indices of existing flowers.
# For middle gaps, calculate possible flowers using (zero_count - 1)//2.
# For leading and trailing gaps, calculate using zero_count//2.
# If there are no existing flowers, maximum flowers = (length + 1)//2.
# Time: O(n) | Space: O(n)

# METHOD 2: Greedy Approach Using Left and Right Checks
# Logic: Traverse the flowerbed and check whether the current position
# and its left and right neighbours are empty.
# If both neighbours are empty, plant a flower immediately and
# update the position to 1 to prevent planting adjacent flowers.
# Stop when the required number of flowers is planted.
# Time: O(n) | Space: O(1)

print("----------------------23-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given an array sorted in non-decreasing order,
# return a new array containing the squares of every element,
# also sorted in non-decreasing order.
#
#
# Input:  [-7, -3, 2, 3, 11]
# Output: [4, 9, 9, 49, 121]
# --------------------------------------------------------------------------------------------
# Method 1 : We all know sorting

# Method 2 : Mentos Method
# We will get two point from left and right...squares of right will be placed right but before 
# placing we will check with leftmost if it's greater or not..
def sorted_squares(nums):
    result = [0] * len(nums)

    left = 0
    right = len(nums)-1
    position = len(nums)-1

    while left <= right:
        left_square = nums[left] ** 2
        right_square = nums[right] ** 2
        if left_square > right_square:
            result[position] = left_square
            left += 1
        else:
            result[position] = right_square
            right -= 1
        position -= 1
    return result
print(sorted_squares([-7, -3, 2, 3, 11]))

print("----------------------24-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array of integers where each integer is between 1 and n,
# find all elements that appear exactly twice.
#
# You must solve this using an additional space complexity of O(1), excluding the output.
#
# Input:  [4, 3, 2, 7, 8, 2, 3, 1]
# Output: [3,2]
# --------------------------------------------------------------------------------------------
# Brute Force Method we know there are many...
# ❌ Method 1: using set
# ❌ Breaks if it appears even number of times..
def present_twice(nums):
    seen = set()
    count = 0
    for num in nums:
        if num in seen:
            count += 1
            seen.remove(num)
        else:
            seen.add(num)
    return set(nums)-seen
print(present_twice([4, 3, 2, 11, 11, 7, 8, 2, 3, 1]))
print(present_twice([4, 3, 2, 11, 11, 11, 7, 8, 2, 3, 1]))
print(present_twice([4, 3, 2, 11, 11, 11, 11, 7, 8, 2, 3, 1]))

# ---------------------------------------------------------------
# ✅ Correct Method : Have to take seen for 1 time, 2 time and 3 time presence
def present_twice(nums):
    seen_1 = set()              # appeared at least 1 time >= 1time
    seen_2 = set()              # appeared at least 2 time >= 3time
    seen_3 = set()              # appeared at least 3 time >= 2time 
    for num in nums:
        if num in seen_2:       # Check >= 2 first -> becomes >= 3
            seen_3.add(num)
        elif num in seen_1:     # Otherwise check >= 1 -> becomes >= 2
            seen_2.add(num)
        else:                   # First time seeing num -> becomes >= 1
            seen_1.add(num)
        # * If we change this if-elif order will fail
    return list(seen_2 - seen_3)
print(present_twice([4, 3, 2, 11, 11, 7, 8, 2, 3, 1]))
print(present_twice([4, 3, 2, 11, 11, 11, 7, 8, 2, 3, 1]))
print(present_twice([4, 3, 2, 11, 11, 11, 11, 7, 8, 2, 3, 1]))

# ----------------------------------------------------------------
# * Mentos Method : Less Complexity
# Trick : Here said integers from 1 to n; so we can think of placing the numbers in their indices posiiton
# Assumption : All elements occurs at most 2 time..and all elements from 1 to n should be present
def present_twice(nums):
    result = []
    for num in nums:
        index = abs(num)-1
        if nums[index]<0:
            result.append(abs(num))
        else:
            nums[index] = -nums[index]
    return result

print(present_twice([4, 3, 2, 11, 11, 7, 8, 9, 10, 2, 3, 1]))

print("----------------------25-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: An array originally contains numbers from 1 to n.
#
# Due to an error:
# - One number appears twice.
# - Another number is missing.
# Find both numbers.
#
# Return the answer as [duplicate, missing].
#
# Input:  [1, 2, 2, 4]
# Output: [2, 3]
# --------------------------------------------------------------------------------------------
# Method 1:
# As 1 to n numbers are present we will give to thier index..if not present in index means missing
def error_find(nums):
    result = [-1] * len(nums)
    duplicate = -1
    missing = -1

    for num in nums:
        index = abs(num)-1
        if result[index] == num:
            duplicate = num
        else:
            result[index] = num
    for i in range(len(result)):
        if result[i] == -1:
            missing = i+1
            break
    return [duplicate, missing]
print(error_find([1, 2, 2, 4]))

# -----------------------------------------------------------------
# Method 2 :
def error_find(nums):
    freq = {}

    duplicate = -1
    missing = -1

    for num in nums:
        freq[num] = freq.get(num,0) + 1
    
    for num in range(1,len(nums)+1):
        if num not in freq:
            missing = num
        elif freq[num] == 2:
            duplicate = num
    return [duplicate,missing]
print(error_find([1, 2, 2, 4]))

# METHOD 1: Index Mapping
# Logic: Create a result array initialized with -1.
# Place each number at its corresponding index (num - 1).
# If that position is already occupied by the same number,
# it indicates a duplicate.
# Finally, the index containing -1 identifies the missing number.
# Time: O(n) | Space: O(n)

# METHOD 2: Frequency Dictionary
# Logic: Count the frequency of each number using a dictionary.
# Traverse the expected range from 1 to n.
# Frequency 2 identifies the duplicate, while an absent key
# identifies the missing number.
# Time: O(n) | Space: O(n)