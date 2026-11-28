"""Problem: Given an integer array nums and an integer k, 
find the maximum average of any contiguous subarray of length k."""

"""Example: nums = [1, 12, -5, -6, 50, 3], k = 4 -> Subarray [12, -5, -6, 50]"""
""" [1,12,-5,-6], [12,-5,-6,50], [-5,-6,50,3]"""


def find_max_avg(nums, k):
    #1. Get the window sum -> (1+12+-5+-6 = 2)
    window_sum = sum(nums[:k])
    max_sum = window_sum
    for right in range(k, len(nums)):
        #expand right and shrink left 
        window_sum += nums[right] - nums[right-k]
        # check condition 
        if window_sum > max_sum:
            max_sum = window_sum
    return max_sum/k
        
