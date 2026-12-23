# You are given an array of integers nums and an integer target,
# Return indices of the two numbers such
# that they add up to target.

# Example 1:
# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation:
# The sum of nums[0] and nums[1] is 2 + 7 = 9, 
# which equals the target. Therefore, the indices [0, 1] are returned.
# NUM1 + complement = TARGET
# complement = TARGET - NUM1 
def sum(arr, k):
    new = {}
    for i, number in enumerate(arr):
        complement = k - number
        if complement in new:
            return list([new[complement], i])
        elif complement not in new:
            new[number] = i
    
        # return False
        
print(sum(arr = [2,7,11,15], k = 17 ))