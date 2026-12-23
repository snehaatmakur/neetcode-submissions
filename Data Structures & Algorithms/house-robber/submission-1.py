from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        @cache
        def money(i):
            if i >= len(nums) or not nums:
                return 0
            
            return nums[i] + max(money(i + 2), money(i + 3))
        
        return max(money(0), money(1))
        