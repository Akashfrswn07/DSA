# Last updated: 12/12/2026, 8:29:00 pm
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        index=0
        for i in range(len(nums)):
            if val != nums[i]:
                nums[index]=nums[i]
                index +=1
        return index
        