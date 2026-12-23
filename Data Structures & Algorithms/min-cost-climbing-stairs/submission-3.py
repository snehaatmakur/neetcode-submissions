from functools import cache
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        @cache
        def stairs(i):
            if i >= len(cost):
                return 0

            return cost[i] + min(stairs(i + 1), stairs(i + 2))
        
        return min(stairs(0), stairs(1))