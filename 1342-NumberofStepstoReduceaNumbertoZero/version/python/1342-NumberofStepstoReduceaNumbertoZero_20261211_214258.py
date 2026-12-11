# Last updated: 11/12/2026, 9:42:58 pm
'''
Iterative approach 
time complexity: O(log n).
Space complexity: O(1).
'''


class Solution:
    def numberOfSteps(self, num: int) -> int:
        steps=0
        while num!=0:
            steps += 1
            if num & 1:
                num -= 1
            else:
                num >>= 1
        return steps