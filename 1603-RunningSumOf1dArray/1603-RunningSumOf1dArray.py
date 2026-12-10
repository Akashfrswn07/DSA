# Last updated: 10/12/2026, 7:18:50 pm
##in place prefix sum
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
       for i in range(1,len(nums)):
            nums[i] += nums[i-1]
       return nums
