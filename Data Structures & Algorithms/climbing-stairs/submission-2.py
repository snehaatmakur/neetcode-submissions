from functools import cache
class Solution:
    def climbStairs(self, n: int) -> int:
        @cache
        def steps(target):
            if target == 0:
                return 1
            
            if target < 0:
                return 0
            
            return steps(target - 1) + steps(target - 2)
        
        return steps(n)