# 217. Contains Duplicate
# Given an integer array nums, 
# return true if any value appears at least twice in the array,
# and return false if every element is distinct.

# Example 1:
# Input: nums = [1,2,3,1]
# Output: true
# Explanation:
# The element 1 occurs at the indices 0 and 3.

def duplicate(nums):
  new = set(nums)
  return len(nums) != len(new)
nums = [1,2,3,1]
print(duplicate(nums))

