print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: A pangram is a sentence that contains every letter of the English alphabet at least once.
# Check whether the given sentence is a pangram. Ignore uppercase and lowercase differences.
#
# Input:
# "The quick brown fox jumps over the lazy dog"
# Output: true
# --------------------------------------------------------------------------------------------
# Thinking : Either I can do by getting in 'abcdef....' or, get count of each character and check 26 or not

# Method 1 :
def is_pangram(s):
    freq = {}
    for ch in s:
        ch = ch.lower()
        if ch.isalpha():                            # If character is alphabet then only joins
            freq[ch] = freq.get(ch,0) + 1
    return len(freq) == 26
print(is_pangram("The quick brown fox jumps over the lazy dog"))

# * NOTE : Rather than Dictionary as we no need counter here we can add in Set
def is_pangram(s):
    seen = set()
    for ch in s.lower():
        if ch.isalpha():                            # If character is alphabet then only joins
            seen.add(ch)
    return len(seen) == 26
print(is_pangram("The quick brown fox jumps over the lazy dog"))

# -------------------------------------------------------------
# Method 2 : Or, we can directly check ch b/w a and z
def is_pangram(s):
    seen = set()
    for ch in s.lower():
        if 'a' <= ch <= 'z':                            # If character is alphabet then only joins
            seen.add(ch)
    return len(seen) == 26
print(is_pangram("The quick brown fox jumps over the lazy dog"))

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given an array containing numbers between 0 and N-1.
# Some numbers may be missing, and some positions may contain -1.
#
# Rearrange the array so that if a number x exists, it is placed at index x.
# Keep -1 at positions for missing numbers.
#
# Input:  [2, 0, 6, 1, 3]
# --------------------------------------------------------------------------------------------
# I think to create a [] array where store presence
def rearrange(arr):
    index_arr = [0] * (len(arr))
    for i in range(len(arr)):
        # print(i)
        if i in arr:
            index_arr[i] = i
        else:
            index_arr[i] = -1
    return index_arr
print(rearrange([2, -1, 4, 1, -1]))  # [-1, 1, 2, -1, 4]
print(rearrange([2, 0, -1, 1, -1]))  # [0, 1, 2, -1, -1]
print(rearrange([-1, -1, -1]))  # [-1, -1, -1]

# But More clean we can do it to initialize with directly [-1]
def rearrange(arr):
    index_arr = [-1] * (len(arr))
    for num in arr:
        if num != -1:
            index_arr[num] = num
    return index_arr
print(rearrange([2, -1, 4, 1, -1]))  # [-1, 1, 2, -1, 4]
print(rearrange([2, 0, -1, 1, -1]))  # [0, 1, 2, -1, -1]
print(rearrange([-1, -1, -1]))  # [-1, -1, -1]

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (I take the ques in wrong way..but approached and revised a good concept Three Pointer Approach)
# Problem statement: Given an array and an integer K,
# find the minimum number of swaps required to bring all elements
# less than or equal to K together in a contiguous group.
# You can swap any two elements.
#
# Input:
# arr = [2, 1, 5, 6, 3]
# K = 3
#
# Output:
# --------------------------------------------------------------------------------------------
# * Method 1 : Three Pointer Approach
# I know it's no needed for such question but just wanted to Practice
def min_swap(arr,k):
    low = 0
    mid = 0
    high = len(arr)-1            
    while mid <= high:
        if arr[mid] <= k:
            arr[low],arr[mid] = arr[mid],arr[low]
            low += 1
        mid += 1
    return arr
print(min_swap([2, 1, 5, 6, 3], 3))

# ❌ Wrong Understanding : I take this question wrong
# According to my Understanding : Take all the elements in one side.

# ----------------------------------------------------------------
# * Method : 
# Sliding Window Technique and check in which window there is minimum contradactory (>k)
def min_swap(arr,k):
    good = sum(1 for x in arr if x<=k)                  # Will give how much <=k elements
    bad = sum(1 for x in arr[:good] if x>k)             # We are taking window of length k
                                                        # in first window how much >k present(false)
    answer = bad                                        # We will slide window and check each window
                                                        # where minimum >k present ==> That will be the ans
    for i in range(good,len(arr)):
        if arr[i-good] > k:
            bad -= 1
        if arr[i] > k:
            bad += 1
        answer = min(answer, bad)
    return answer
print(min_swap([2, 1, 5, 6, 3], 3))

print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Learnt about Sort Lexicographically concept + Wrong method done by me..Good)
# Problem statement: Given a list of intervals,
# merge all intervals that overlap and return the resulting non-overlapping intervals.
#
# Input:
# intervals = [[1,3], [2,6], [8,10], [15,18]]
#
# Output: [[1,6], [8,10], [15,18]]
# --------------------------------------------------------------------------------------------
# First for Interval type ques we need to sort things on basis of Start time
# loop from 1st index to last and check if the Start time in b/w prev time append
def merge_overlap_intervals(arr):
    inter = sorted(arr, key=lambda x:x[0])
    result = []
    for i in range(1,len(inter)):
        if inter[i][0] >= inter[i-1][0] and inter[i][0] <= inter[i-1][1]:
            result.append([inter[i-1][0],inter[i][1]])
        else:
            result.append([inter[i][0],inter[i][1]])
    return result
print(merge_overlap_intervals([[1,3], [2,6], [8,10], [15,18]]))
# ❌ Big Bugs are there :
# 1. It checks with previous one only...but what if [1,3][1,4][1,5] --> will fail
# 2. If first two intervals not matched it missed interval[0] 

# ---------------------------------------------------------------
# ✅ Method :
def merge_overlap_intervals(arr):
    intervals = sorted(arr)                 # * [[1, 3], [2, 6], [8, 10], [15, 18]].sort()
                                            # ? How will this Sort?
                                            # Python sorts lists lexicographically (like dictionary order).
                                            # [1,3] vs [2,6] --> 1<2
                                            # [1,2] vs [1,3] --> 1 == 1; 2<3
    merged = []
    for interval in intervals:
        if not merged or interval[0] > merged[-1][1]:       # if in last of merged(recently added list)
                                                            # current interval's finish > last added's finish
                                                            # ? Why not merged is imp?
                                                            # otherwise merged[-1] will give error
            merged.append(interval)
        else:
            merged[-1][1] = max(
                merged[-1][1],interval[1]
            )
    return merged
print(merge_overlap_intervals([[1,3], [2,6], [8,10], [15,18]]))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem statement: Given a list of intervals representing activities,
# select the maximum number of activities that can be performed without overlapping.
# Assume an activity ending at time 3 can be followed by another activity starting at time 3.
#
# Input:
# intervals = [[1,3], [2,4], [3,5], [5,7]]
#
# Output:
# --------------------------------------------------------------------------------------------
# ? Problem : I was doing normal Sort but here we need to sort based on ending time
# * Solution : Need to sort here based on Ending time
def no_overlapped_count(arr):
    if not arr:
        return 0

    intervals = sorted(arr, key=lambda x: x[1])
    current_end = intervals[0][1]
    count = 1 
    for start, end in intervals[1:]:
        if start >= current_end:
            count += 1
            current_end = end
    return count
print(no_overlapped_count([[1, 3], [2, 4], [3, 5], [5, 7]]))      # Output: 3
print(no_overlapped_count([[1, 10], [2, 3], [4, 5], [6, 7]]))     # Output: 3

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI  (First of all I did't understood the ques by reading only)
# * (Very GOod Question, Tricky kind of New Approach)
# Problem statement: Given an array containing a permutation of numbers from 0 to N-1,
# start from an index and repeatedly use the value at the current index as the next index.
#
# Find the maximum number of distinct indices visited before an index repeats.
#
# Input:
# arr = [5, 4, 0, 3, 1, 6, 2]
# Output: 4
# --------------------------------------------------------------------------------------------
# Current index → value at that index → next index
# index = 0
# 0 → 5
# 5 → 6
# 6 → 2
# 2 → 0
# The main thing is once a index is visited after rotating if that same index came find that max
# Start-Index	    Path	           Count
# 0	            0→ 5→6→2→0	            4
# 1	            1→ 4→1	                2
# 2	            2→ 0→5→6→2	            4
# 3	            3→ 3	                1
# 4	            4→ 1→4	                2
# 5	            5→ 6→2→0→5	            4
# 6	            6→ 2→0→5→6	            4

def max_indices(arr):
    visited = [False] * len(arr)
    answer = 0

    for i in range(len(arr)):
        if not visited[i]:          # * If this index already belongs to a cycle I've explored before, skip it
                                    # i = 0  ✅ Explore
                                    # i = 1  ✅ Explore
                                    # i = 2  ❌ Skip
                                    # i = 3  ✅ Explore
                                    # i = 4  ❌ Skip
                                    # i = 5  ❌ Skip
                                    # i = 6  ❌ Skip
                                    # * If we don't do this no issue but only irrelevant iteration
                                    # i=0 ; 5→6→2→0
                                    # i=2 ; 0→5→6→2
                                    # Both Cycle same why to explore again?
            count = 0
            current = i
            while not visited[current]:             # IF it become true i.e. we returned
                visited[current] = True
                count += 1
                current = arr[current]              # why this step..next onwards we will go to that index
            answer = max(answer,count)
    return answer
print(max_indices([5, 4, 0, 3, 1, 6, 2]))

print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (First of all I did't understood the ques by reading only)
# * Method 1 done by me..
# * Method 2 is also nice...
# Problem statement: The Count and Say sequence
# is generated by describing the digits of the previous term.
#
# The first few terms are:
#
# 1         - one 1
# 11        - 1 1  - two 1
# 21        - 2 1  - one 2 one 1
# 1211      - 1 2 1 1   - one 1 one 2 two 1
# 111221    - 1 1 1 2 2 1
# 312211
# --------------------------------------------------------------------------------------------
# First try to find consecutive number how much & whice one
# let say 222 --> 3 & 2 --> 32
# Method 1 :
def seq_generation(terms,n):
    result = [terms]
    for _ in range(n-1):
        curr_seq = terms[0]
        repetation = 1
        new_terms = ""
        for term in terms[1:]:
            if term == curr_seq:
                repetation += 1
            else:
                new_terms += str(repetation) + str(curr_seq)
                curr_seq = term
                repetation = 1
        # For Last Group
        new_terms += str(repetation) + str(curr_seq)
        terms = new_terms
        result.append(new_terms)
    return result
print(seq_generation("1",5))
print(seq_generation("1211",2))

# ---------------------------------------------------------------------
# Method 2 :
def seq_generation(terms,n):
    result = [terms]
    for _ in range(n-1):                    # _ is for we just want that loop 
                                            # n-1 ; b/c we need 4 loop for 5
        new_terms = ""

        i = 0                               # Iterating through every element of terms
        while i < len(terms):
            count = 1                       # Already taking the first element in count 
                                            # if next element != currrent just add in result 
                                            # Otherwise start loop to add in result
            while (i+1 < len(terms) and terms[i] == terms[i+1]):
                count += 1
                i += 1
            new_terms += str(count) + terms[i]
            i += 1
        terms = new_terms                    # * Why updating this terms is important?
                                             # To enter in next loop
        result.append(terms)
    return result
print(seq_generation("1",5))
print(seq_generation("1211",2))


# METHOD 1: Using For Loop + Previous Character Tracking
# Logic: Track the current character and its repetition count.
# When the character changes, append count + character to the result.
# Handle the final group separately after the loop.
# Time: O(n) per generation | Space: O(n)

# METHOD 2: Using Nested While Loops
# Logic: Traverse the string and count consecutive occurrences
# of each character. Append count + character, then move to
# the next group.
# Time: O(n) per generation | Space: O(n)

print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# * I thought it was Easy but not...it has good understanding of nearest occupied seat concept
# Problem statement: An array represents seats in a row.
# 1 represents an occupied seat and 0 represents an empty seat.
# Find the maximum possible distance from an empty seat to its nearest occupied seat.
#
# seats = [1, 0, 0, 0, 1, 0, 1]
# Output: 2
# --------------------------------------------------------------------------------------------

# METHOD 1 :
# here it's not like to find distance b/w 0 and 1 ; we have to find distance b/w 0 and 1 for each zeros
# ? Why?
# I am taking distance b/w two 1 position then // 2 to get closest from zero

def max_dist_to_closest(seats):
    last_person = -1                # initializing with -1 to identify for 1st one
    max_dist = 0

    for i in range(len(seats)):
        if seats[i] == 1:
            if last_person == -1:
                max_dist = i
            else:
                max_dist = max(
                    max_dist,
                    (i-last_person) // 2
                )
            last_person = i
    
    # Trailing zeros: sitting at the last index gives the full streak distance
    if last_person != len(seats)-1:
        max_dist = max(max_dist, len(seats)-last_person-1)
    return max_dist
print(max_dist_to_closest([1, 0, 0, 0, 1, 0, 1]))        # Output: 2
print(max_dist_to_closest([1, 0, 1]))                    # Output: 1
print(max_dist_to_closest([1, 0, 0, 0, 0, 0, 1]))        # Output: 3
print(max_dist_to_closest([0, 0, 0, 1]))                 # Output: 3
print(max_dist_to_closest([1, 0, 0, 0]))                 # Output: 3

# ---------------------------------------------------------------------------
# METHOD 2 :

# Concept  :
# 0 can have in b/w two 1 --> max_dis = no of zeroes+1 // 2 {kind of middle se distance}
# o can have in leading   --> max_dis = no of zeros
# 0 can have in trailing  --> max_dis = no of zeros

def max_dist_to_closest(seats):
    max_dist = 0
    current_zeros = 0
    seen_one = False            # it's to check if 1 was in lead or not

    for seat in seats:
        if seat == 0:
            current_zeros += 1
        else:                   # seat == 1
            if not seen_one:                                # Leading zeros: sitting at index 0 gives the full streak distance
                max_dist = max(max_dist, current_zeros)
            else:                                           # Middle zeros: sitting in the center splits the gap in half
                max_dist = max(max_dist, (current_zeros + 1)//2)    
            seen_one = True
            current_zeros = 0
    
    # Trailing zeros: sitting at the last index gives the full streak distance
    max_dist = max(max_dist, current_zeros)
    
    return max_dist

print(max_dist_to_closest([1, 0, 0, 0, 1, 0, 1]))        # Output: 2
print(max_dist_to_closest([1, 0, 1]))                    # Output: 1
print(max_dist_to_closest([1, 0, 0, 0, 0, 0, 1]))        # Output: 3
print(max_dist_to_closest([0, 0, 0, 1]))                 # Output: 3
print(max_dist_to_closest([1, 0, 0, 0]))                 # Output: 3

# METHOD 1: Using Last Occupied Index
# Logic: Track the previous occupied seat. Calculate distance
# for leading zeros, middle gaps using (i-last_person)//2,
# and trailing zeros using the remaining array length.
# Time: O(n) | Space: O(1)

# METHOD 2: Using Consecutive Zero Counting
# Logic: Count consecutive zeros and handle three cases:
# Leading zeros = count
# Middle zeros = (count + 1)//2
# Trailing zeros = count
# Time: O(n) | Space: O(1)

print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Didn't understood the problem, but after understanding did code myself...)
# * Method 2 is little unique
# There are n kids, and each kid has some candies.
# You are also given some extra candies.
#
# For each kid, check whether giving them all the extra candies
# would make their total candies greater than or equal to the maximum candies currently held by any kid.
#
# Input:
# candies = [2, 3, 5, 1, 3]
# extraCandies = 3

# Output : [True,True,True,False,True]
# --------------------------------------------------------------------------------------------
# We have to check current maximum and loop through each give them and check if it's greater than or not
def check_candies(candies,extraCandies):
    maximum = max(candies)
    result = [False]*len(candies)

    for i in range(len(candies)):
        if candies[i] + extraCandies >= maximum:
            result[i] = True
    return result
print(check_candies([2, 3, 5, 1, 3], 3))

# ------------------------------------------------------
# * Method 2 : Mentos Zindaagi
def check_candies(candies,extraCandies):
    maximum = max(candies)
    result = []

    for candy in candies:
        result.append(candy+extraCandies >= maximum)       # -> Condition is itself True /False
    return result
print(check_candies([2, 3, 5, 1, 3], 3))

print("----------------------10-----------------------")
# --------------------------------------------------------------------------------------------
# You are given an array of size 2N in the following format:
# Input:
# [x1, x2, ..., xn, y1, y2, ..., yn]
#
# Output:
# [x1, y1, x2, y2, ..., xn, yn]
#
# input:
# nums = [2, 5, 1, 3, 4, 7]
# --------------------------------------------------------------------------------------------
# We have size 2N --> x1...xn will be first n terms
def rearrange(arr):
    total = len(arr)
    n = total // 2                  # For length = 8 --> n = 4
    x_terms = arr[:n]               # First 4 terms
    y_terms = arr[n:]               # Last 4 terms

    result = []

    for x,y in zip(x_terms,y_terms):
        result.extend([x,y])
    return result

print(rearrange([2, 5, 1, 3, 4, 7]))

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# Given an array of integers, check whether there are two different indices i and j such that:
#
# a[i] = 2*a[j]
#
# Input:
# arr = [10, 2, 5, 3]
#
# Output: True
# --------------------------------------------------------------------------------------------
# Method 1 : 
# We can obviously do with for loops inside for loop

# Method 2 : Set Theory
def check_if_present(arr):
    s = set(arr)
    is_seen = False

    for num in arr:
        if 2*num in s:
            is_seen = True
    return is_seen
print(check_if_present([10, 2, 5, 3]))

print("----------------------12-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Ques is not tough but New Concept array.count())
# Given an integer array, calculate the sum of elements that appear exactly once.
#
# Input:
# nums = [1, 2, 3, 2]
#
# Output: 4
# --------------------------------------------------------------------------------------------
# We may be think like to create dictionary
# * array.count(value) --> used to count how many times a value appears in a list (array-like list)
def appear_once_sum(arr):
    total = 0
    for num in arr:
        if arr.count(num) == 1:
            total += num
    return total
    
print(appear_once_sum([1, 2, 3, 2]))

print("----------------------13-----------------------")
# --------------------------------------------------------------------------------------------
# You are given two arrays:
# - nums: contains values.
# - index: contains positions where the corresponding values should be inserted.
# For every element nums[i], insert it into the target array at position index[i].
#
# Input:
# nums = [0, 1, 2, 3, 4]
# index = [0, 1, 2, 2, 1]
#
# Output:
# [0]
# [0,1]
# [0,1,2]
# [0,1,3, 2]
# [0,4,1,3,2]
# --------------------------------------------------------------------------------------------
# We have to use array.insert(index,value)
def arr_insert(nums,indexes):
    result = []
    for num,index in zip(nums,indexes):
        result.insert(index,num)
        print(result)
print(arr_insert([0, 1, 2, 3, 4], [0, 1, 2, 2, 1]))

print("----------------------14-----------------------")
# --------------------------------------------------------------------------------------------
# A sentence contains words where each word ends with a number indicating its original position.
# Rearrange the words according to these numbers and remove the numbers from the final sentence.
# Assumption : Sentence is not > 9 index
#
# Input:
# s = "is2 sentence4 This1 a3"
#
# Output:
# --------------------------------------------------------------------------------------------
def rearrange_position(s):
    sent_arr = s.split()
    result = [0]*len(sent_arr)
    for sent in sent_arr:
        index = int(sent[-1])-1
        word = sent[:-1]
        result[index] = word
    return " ".join(result)
print(rearrange_position("is2 sentence4 This1 a3"))

print("----------------------15-----------------------")
# --------------------------------------------------------------------------------------------
# A word is considered correctly capitalized if:
# 1. All letters are uppercase.
# 2. All letters are lowercase.
# 3. Only the first letter is uppercase.
# Check whether the given word follows any of these rules.
#
#
# Input:
# word = "USA"
# Output:
# --------------------------------------------------------------------------------------------
def correct_capitalized(word):
    if not word:
        return False


    all_lowercase = True
    for ch in word:
        if "a" <= ch <= "z":
            continue
        else:
            all_lowercase = False
    
    all_uppercase = True
    for ch in word:
        if "A" <= ch <= "Z":
            continue
        else:
            all_uppercase = False
    
    first_letter_upper = True if "A" <= word[0] <= "Z" else False
    for ch in word[1:]:
        if "a" <= ch <= "z":
            continue
        else:
            first_letter_upper = False
    
    return all_lowercase or all_uppercase or first_letter_upper
print(correct_capitalized("USA"))
print(correct_capitalized("USsA"))
print(correct_capitalized("ssiga"))
print(correct_capitalized("Ssiga"))

# -------------------------------------------------------------------
# Method 2 : Mentos Zindagi (using built in methods)
def correct_capitalized(word):
    return word.isupper() or word.islower() or word.istitle()
print(correct_capitalized("USA"))
print(correct_capitalized("USsA"))
print(correct_capitalized("ssiga"))
print(correct_capitalized("Ssiga"))

print("----------------------16-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Not Tough but good one)
# A command string contains the following patterns:
# - G means "G"
# - () means "o"
# - (al) means "al"
# Convert the complete command into its interpreted string.
#
# Input:
# command = "G()(al)"
#
# Output: "Goal"
# --------------------------------------------------------------------------------------------
def interpret(command):
    result = ""

    i = 0
    while i < len(command):
        if command[i] == "G":
            result += 'G'
            i += 1
        elif command[i:i+2] == "()":
            result += "o"
            i += 2
        elif command[i:i+4] == "(al)":
            result += 'al'
            i += 4
    return result
print(interpret("G()(al)"))

print("----------------------17-----------------------")
# --------------------------------------------------------------------------------------------
# You are given an IP address as a string.
# Replace every dot . with [.].
#
# Input:
# address = "1.1.1.1"
# Output:
# --------------------------------------------------------------------------------------------
address = "1.1.1.1"
new_add = address.replace(".","[.]")
print(new_add)

print("----------------------18-----------------------")
# --------------------------------------------------------------------------------------------
# You are given an array containing an even number of elements.
#
# Repeat the following operation until the array becomes empty:
# 1. Find the smallest element and append it to a new array.
# 2. Find the smallest remaining element and append it next.
# 3. Repeat this process.
# However, the order of each pair in the new array should be reversed: second smallest first, then smallest.
#
# Input:
# nums = [5, 4, 2, 3]
# Output:
# --------------------------------------------------------------------------------------------
# We can do it by either inserting in first position or, append and reverse at last...i will follow first
def numer_game(nums):
    nums.sort()
    result = []
    
    for i in range(0,len(nums),2):
        result.append(nums[i+1])
        result.append(nums[i])
    
    return result
print(numer_game([5, 4, 2, 3]))

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Question is Easy but learnt a new concept of s.replace...)
# Problem: Given a string and a target substring,
# remove every occurrence of the target substring from the original string.
# Find the Number of Removal
#
# Input:
# String = "daabcbaabcbc"
# Target = "abc"
#
# Output: "dab"
# --------------------------------------------------------------------------------------------
# Problem is substring in string only give value based on first occurance...how to make it or repeating 
# Solution : while, untill the corresponding 'abc' is coming we need to remove that
# "daabcbaabcbc" --> "dabaabcbc" --> "daabcbabc" --> "dab"

# Method 1 :
# Problem : Count will be wrong result
def remove_occurance(s,t):
    removal_count = 0
    while t in s:
        s = s.replace(t, "")
        removal_count += 1
    return s, removal_count
print(remove_occurance("daabcbaabcbc", 'abc'))              # ❌ 2 ✅ 3

# ---------------------------------------------------------------------
# Method 2 :
def remove_occurance(s,t):
    removal_count = 0
    while t in s:
        s = s.replace(t, "", 1)
        removal_count += 1
    return s, removal_count
print(remove_occurance("daabcbaabcbc", 'abc'))              # 3

# * Key Difference:
# s.replace("abc", "")
#     Removes all CURRENT occurrences once.
#     Problem : Will not check again..
#
# s.replace("abc", "", 1)
#     Removes only the first occurrence.
#     Problem : Will not check again..
#
# while "abc" in s:
#     s = s.replace("abc", "", 1)
#     Re-searches the updated string after every removal,
#     allowing newly formed occurrences to be removed.
#
# while "abc" in s:
#     s = s.replace("abc", "")
#     Re-searches the updated string after every removal of all occurances once
