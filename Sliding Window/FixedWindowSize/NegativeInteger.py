"""Given an array arr and window size k,
 find the first negative number in each contiguous subarray of size k. 
 If a window has no negative number, record 0."""

"""Example: arr = [12, -1, -7, 8, -15, 30, 16, 28], k = 3 -> Output: [-1, -1, -7, -15, -15, 0]"""

from collections import deque

def find_first_negative_integer(nums:list[int], k:int )->list[int]:
     output_list = []
     """Instead of re-scanning inside each window for a negative number, 
     keep a queue (collections.deque) storing the indices of negative numbers
     currently inside the window"""
     neg_indices: deque[int] = deque()

     # getting the list of indices for negative numbers
     for right , val in enumerate(nums):
          if val <0:
               neg_indices.append(right)
          # Remove indices that fall outside the current window of size k
          while neg_indices and neg_indices[0] <= right - k:
            neg_indices.popleft()

        # Record answer once the window reaches size k
          if right >= k - 1:
            output_list.append(nums[neg_indices[0]] if neg_indices else 0)

     return output_list
    

  
          
