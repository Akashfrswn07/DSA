# Last updated: 10/12/2026, 7:29:20 pm
## prefix sum array 
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        n=len(nums)
        r=[0]*n
        r[0]=nums[0]
        for i in range(1,n):
          r[i] = nums[i] + r[i-1]
        return r
