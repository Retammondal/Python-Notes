print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an integer array banned, an integer n, and a maximum allowed sum maxSum,
# select as many distinct integers as possible from the range [1, n]
# without selecting banned numbers or exceeding maxSum.
#
# Input:
# banned = [1, 6, 5]
# n = 5
# maxSum = 6
#
# Output:
# --------------------------------------------------------------------------------------------
def select_num(banned,n,maxSum):
    banend_set = set(banned)

    total = 0
    count = 0

    for i in range(1,n+1):
        if i not in banned:
            if total + i <= maxSum:
                total += i
                count += 1
            else:
                break

    return count
print(select_num([1, 6, 5], 5, 6))

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given an integer n. Construct an array containing the first n positive odd numbers.
# In one operation,
# you can increase one element by 2 and decrease another element by 2.
# Find the minimum number of operations needed to make all elements equal.
#
# Input: n = 3
# --------------------------------------------------------------------------------------------
# if n is odd = 3 --> 1,3,5 --> 2 operation
# if n is odd  = 5 --> 1,3,5,7,9 --> 6 operation
# If increase +2 together -2 is needed
# Go nearby it's middle element
# of it's middle element in left if there is 5 nums --> 1+2+3+4+5 = 15 operations needed n(n+1)/2
def operation_sindoor(n):
    if n % 2 == 0:                  # Not possible
        return -1

    mid = (n-1) // 2                    # n --> len(array) 
                                    # considering 0,1,2,...(index like)
    left_count = mid
    right_count = n - mid - 1

    total_changes = (
        left_count * (left_count + 1) // 2
        + right_count * (right_count + 1) // 2
    )
    return total_changes // 2
print(operation_sindoor(3))
print(operation_sindoor(5))
