# Last updated: 10/12/2026, 7:34:01 pm
'''
solved by inplace prefix sum 
time complexity - O(n)

space complexity - O(1)
'''

## inplace prefix sum array 
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        for i in range(1,len(nums)):
            nums[i] += nums[i-1]
        return nums
