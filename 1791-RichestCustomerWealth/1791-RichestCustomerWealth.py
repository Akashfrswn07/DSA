# Last updated: 12/12/2026, 4:11:59 am
class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        rich=0
        for i in accounts:
            rich = max(rich,sum(i))
        return rich
